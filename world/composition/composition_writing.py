"""Wayfarer writing desks. The code desk interprets a finite subset of Python."""
import ast
import builtins
import keyword
import operator
import re

WORD = re.compile(r"[^\W_]+(?:['’-][^\W_]+)*", re.UNICODE)
NAME = re.compile(r"[a-z][a-z0-9_]{0,39}\Z")
MAX_SOURCE = 8192
MAX_ENTRIES = 128
MAX_VALUE = 1_000_000
MAX_FUNCTIONS = 16
MAX_MODULE = 64_000
SAFE_CALLS = {"abs": abs, "min": min, "max": max}
RESERVED = frozenset(dir(builtins)) | frozenset(keyword.kwlist)
OPERATIONS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
              ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod}
COMPARISONS = {ast.Eq: operator.eq, ast.NotEq: operator.ne, ast.Lt: operator.lt,
               ast.LtE: operator.le, ast.Gt: operator.gt, ast.GtE: operator.ge}
STOP_WORDS = frozenset("about after again also and away before from have into just like over than that the their them there these they this those upon very were what when where which will with your".split())

TEXT = {
    "field-guide": ("A field guide", "md",
                    "Write a guide that a visitor can use to observe, try, and check something in a world.",
                    "Use the Markdown headings ## Observe, ## Try and ## Check once each. Write at least 18 words under each and 75 words overall.",
                    "## Observe\n\n## Try\n\n## Check"),
    "two-perspectives": ("One place, two views", "txt",
                         "Describe one place from two perspectives, then write what the two accounts illuminate together.",
                         "Use Voice I, Voice II and Afterword as headings on separate lines. Write at least 18 words under each and 75 words overall.",
                         "Voice I\n\nVoice II\n\nAfterword"),
    "verse-cycle": ("A returning motif", "txt",
                    "Write two or more stanzas for a reading. Return to an image or word in each successive stanza.",
                    "Separate stanzas with a blank line. Each needs at least four lines and 18 words. Adjacent stanzas must share a word of at least four letters other than a common stop word.",
                    ""),
}

# Each named function is independently checkable. Cases are public exercise
# examples, never a claim that the submission works on every possible input.
CODE = {
    "rain-gauge": (
        "Repair the rain gauge",
        "Write rain(reading) to clamp an integer reading to 0..30. Write rain_total(a, b, c) to add three clamped readings.",
        (("rain", (("reading",), [((-4,), 0), ((0,), 0), ((7,), 7), ((30,), 30), ((50,), 30)])),
         ("rain_total", (("a", "b", "c"), [((-2, 3, 40), 33), ((0, 0, 0), 0), ((5, 7, 9), 21), ((31, 32, 33), 90)])))),
    "pitch-step": (
        "Detect a melodic turn",
        "Write direction(a, b) returning -1, 0 or 1 for a falling, repeated or rising note. Write turning(a, b, c) returning 1 when a melody reverses direction without a repeated note and 0 otherwise.",
        (("direction", (("a", "b"), [((48, 60), 1), ((70, 65), -1), ((64, 64), 0)])),
         ("turning", (("a", "b", "c"), [((60, 65, 61), 1), ((72, 65, 68), 1), ((60, 62, 64), 0), ((65, 63, 63), 0), ((66, 66, 68), 0)])))),
    "room-budget": (
        "Make room for an ensemble",
        "For nonnegative integers, write available(capacity, occupied) to count empty seats, with a minimum of zero. Write admit(capacity, occupied, requested) to count how many of the new visitors fit.",
        (("available", (("capacity", "occupied"), [((4, 1), 3), ((3, 5), 0), ((0, 0), 0)])),
         ("admit", (("capacity", "occupied", "requested"), [((8, 2, 4), 4), ((8, 7, 9), 1), ((8, 9, 2), 0), ((3, 0, 0), 0)])))),
}


def challenges(kind):
    """Return JSON-ready exercises and their visible acceptance checks."""
    if kind == "text":
        return [dict(id=k, title=t, extension=ext, brief=b, rules=r,
                     starter=s, examples=[]) for k, (t, ext, b, r, s) in TEXT.items()]
    if kind != "code":
        raise ValueError("Choose the text or code desk.")
    rows = []
    for identifier, (title, brief, functions) in CODE.items():
        starter = "\n\n".join(f"def {name}({', '.join(args)}):\n    return 0"
                               for name, (args, _) in functions)
        examples = [dict(function=name, args=list(a), expected=b)
                    for name, (_, cases) in functions for a, b in cases]
        rows.append(dict(id=identifier, title=title, brief=brief, extension="py", starter=starter,
                         rules="Define both functions. Use integer inputs, local assignments, a final return, comparisons, conditional expressions, +, -, *, //, %, abs, min, max, or calls to your other functions. All listed examples must pass.",
                         examples=examples))
    return rows


def _record(kind, challenge_id):
    if kind == "text" and challenge_id in TEXT:
        return TEXT[challenge_id]
    if kind == "code" and challenge_id in CODE:
        return CODE[challenge_id]
    raise ValueError("Unknown writing desk or exercise.")


def _clean(text, limit):
    if not isinstance(text, str) or len(text) > limit:
        raise ValueError(f"Provide text of at most {limit} characters.")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if not text.strip() or any(ord(ch) < 32 and ch not in "\n\t" for ch in text):
        raise ValueError("Use nonempty text without control characters.")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("Text must be exportable as UTF-8.") from exc
    return text.strip("\n")


def _name(value):
    if not NAME.fullmatch(value) or value in RESERVED or "__" in value:
        raise ValueError("Use a short lowercase name for each function, parameter and local variable.")
    return value


def _number(value):
    if type(value) not in (int, bool) or abs(value) > MAX_VALUE:
        raise ValueError("The code desk supports integers from -1000000 through 1000000.")
    return value


def _check_expr(node, known):
    if isinstance(node, ast.Name):
        if node.id not in known:
            raise ValueError(f"Unknown local variable {node.id}.")
    elif isinstance(node, ast.Constant):
        _number(node.value)
    elif isinstance(node, ast.BinOp) and type(node.op) in OPERATIONS:
        _check_expr(node.left, known)
        _check_expr(node.right, known)
    elif isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd, ast.Not)):
        _check_expr(node.operand, known)
    elif isinstance(node, ast.Compare) and all(type(op) in COMPARISONS for op in node.ops):
        for child in [node.left, *node.comparators]:
            _check_expr(child, known)
    elif isinstance(node, ast.BoolOp) and isinstance(node.op, (ast.And, ast.Or)):
        for child in node.values:
            _check_expr(child, known)
    elif isinstance(node, ast.IfExp):
        for child in (node.test, node.body, node.orelse):
            _check_expr(child, known)
    elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and not node.keywords:
        name = node.func.id
        if name not in SAFE_CALLS:
            _name(name)
        if name in known:
            raise ValueError("A variable cannot be called as a function.")
        if not 1 <= len(node.args) <= 6:
            raise ValueError(f"{name} needs between one and six positional arguments.")
        if name == "abs" and len(node.args) != 1:
            raise ValueError("abs needs one argument.")
        if name in ("min", "max") and len(node.args) < 2:
            raise ValueError(f"{name} needs at least two integer arguments.")
        for child in node.args:
            _check_expr(child, known)
    else:
        raise ValueError(f"{type(node).__name__} is outside the code desk's integer-expression language.")


def _parse(source):
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError, RecursionError) as exc:
        raise ValueError(f"Python syntax could not be read: {getattr(exc, 'msg', str(exc))}") from exc
    pending = [(tree, 0)]
    count = 0
    while pending:
        node, depth = pending.pop()
        count += 1
        if count > 800 or depth > 32:
            raise ValueError("Shorten the module or simplify its nested expressions.")
        pending.extend((child, depth + 1) for child in ast.iter_child_nodes(node))
    if not 1 <= len(tree.body) <= MAX_FUNCTIONS:
        raise ValueError("A code contribution needs one to sixteen function definitions.")
    names = set()
    for func in tree.body:
        if not isinstance(func, ast.FunctionDef) or func.decorator_list or func.returns or getattr(func, "type_params", []):
            raise ValueError("Use plain function definitions without decorators or annotations.")
        if _name(func.name) in names:
            raise ValueError(f"Define {func.name} once in each revision.")
        names.add(func.name)
        args = func.args
        if (args.posonlyargs or args.vararg or args.kwarg or args.kwonlyargs or args.defaults
                or not 1 <= len(args.args) <= 6 or any(arg.annotation for arg in args.args)):
            raise ValueError("Each function takes one to six plain positional parameters.")
        known = {_name(a.arg) for a in args.args}
        if len(known) != len(args.args):
            raise ValueError("Repeated parameter name.")
        body = func.body
        if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
            body = body[1:]
        if not body or not isinstance(body[-1], ast.Return) or len(body) > 25:
            raise ValueError("End each function with a return after at most 24 local assignments.")
        for line in body[:-1]:
            if not isinstance(line, ast.Assign) or len(line.targets) != 1 or not isinstance(line.targets[0], ast.Name):
                raise ValueError("Before the final return, use local assignments only.")
            _check_expr(line.value, known)
            known.add(_name(line.targets[0].id))
        _check_expr(body[-1].value, known)
        # Python treats a later assignment as a local binding throughout a
        # function, including an earlier call. Keep export and preview aligned.
        if any(call.func.id in known for call in ast.walk(func) if isinstance(call, ast.Call)):
            raise ValueError("A called function and a local variable cannot share a name.")
    return tree


def validate_contribution(kind, challenge_id, contribution):
    _record(kind, challenge_id)
    text = _clean(contribution, MAX_SOURCE)
    if kind == "code":
        _parse(text)
    elif challenge_id == "verse-cycle":
        if len(WORD.findall(text)) < 18 or len([s for s in text.splitlines() if s.strip()]) < 4:
            raise ValueError("Contribute at least four verse lines and 18 words.")
    elif len(WORD.findall(text)) < 24:
        raise ValueError("Contribute a complete passage of at least 24 words.")
    return text


def _contributions(sequence):
    if not isinstance(sequence, (list, tuple)) or len(sequence) > MAX_ENTRIES:
        raise ValueError("Supply up to 128 ordered contributions.")
    return sequence


def _program(sequence, *, resolve):
    """Replace functions by name, retaining other authors' code and comments."""
    funcs = {}
    sources = {}
    for raw in _contributions(sequence):
        text = _clean(raw, MAX_SOURCE)
        tree = _parse(text)
        lines = text.split("\n")
        begin = 0
        for i, func in enumerate(tree.body):
            stop = len(lines) if i == len(tree.body) - 1 else func.end_lineno
            sources[func.name] = "\n".join(lines[begin:stop]).strip("\n")
            funcs[func.name] = func
            begin = stop
        if len(funcs) > MAX_FUNCTIONS:
            raise ValueError("Keep the shared module to sixteen functions or fewer.")
    source = "\n\n".join(sources.values())
    if len(source) > MAX_MODULE:
        raise ValueError("Keep the shared module to 64000 characters or fewer.")
    # Reparse the exact export, including the fixed UTF-8 declaration. Source
    # comments, including encoding hints, must never change preview semantics.
    source = "# coding: utf-8\n\n" + source + "\n" if source else ""
    funcs = {f.name: f for f in _parse(source).body} if source else {}
    resolved = set()

    def visit(name, active):
        if name in active:
            raise ValueError("Recursive calls are outside the code desk.")
        if name in resolved:
            return
        for node in ast.walk(funcs[name]):
            if isinstance(node, ast.Call) and node.func.id not in SAFE_CALLS:
                callee = funcs.get(node.func.id)
                if callee is None or len(callee.args.args) != len(node.args):
                    raise ValueError(f"Define {node.func.id} with {len(node.args)} positional parameters.")
                visit(node.func.id, active | {name})
        resolved.add(name)

    # A draft may refer to functions to be written in a later contribution.
    if resolve:
        for name in funcs:
            visit(name, set())
    return funcs, source


class _Runner:
    """Integer arithmetic, no object lookup, iteration or host callbacks."""
    def __init__(self, functions):
        self.functions = functions
        self.steps = 0
        self.stack = []

    def call(self, name, values):
        if name in self.stack:
            raise ValueError("Recursive calls are outside the code desk.")
        if name in SAFE_CALLS:
            return _number(SAFE_CALLS[name](*values))
        func = self.functions.get(name)
        if func is None or len(func.args.args) != len(values):
            raise ValueError(f"Missing function or wrong number of arguments for {name}.")
        self.stack.append(name)
        locals_ = {arg.arg: _number(v) for arg, v in zip(func.args.args, values)}
        try:
            for line in func.body:
                if isinstance(line, ast.Assign):
                    locals_[line.targets[0].id] = self.value(line.value, locals_)
                elif isinstance(line, ast.Return):
                    return self.value(line.value, locals_)
        finally:
            self.stack.pop()

    def value(self, node, locals_):
        self.steps += 1
        if self.steps > 1200:
            raise ValueError("The example exceeded its 1200-step allowance.")
        if isinstance(node, ast.Constant):
            return _number(node.value)
        if isinstance(node, ast.Name):
            return locals_[node.id]
        if isinstance(node, ast.BinOp):
            left, right = self.value(node.left, locals_), self.value(node.right, locals_)
            if isinstance(node.op, (ast.FloorDiv, ast.Mod)) and right == 0:
                raise ValueError("Division by zero in this example.")
            return _number(OPERATIONS[type(node.op)](left, right))
        if isinstance(node, ast.UnaryOp):
            value = self.value(node.operand, locals_)
            if isinstance(node.op, ast.Not):
                return not value
            return -value if isinstance(node.op, ast.USub) else +value
        if isinstance(node, ast.BoolOp):
            for item in node.values:
                value = self.value(item, locals_)
                if (isinstance(node.op, ast.And) and not value) or (isinstance(node.op, ast.Or) and value):
                    break
            return value
        if isinstance(node, ast.Compare):
            value = self.value(node.left, locals_)
            for op, right in zip(node.ops, node.comparators):
                other = self.value(right, locals_)
                if not COMPARISONS[type(op)](value, other):
                    return False
                value = other
            return True
        if isinstance(node, ast.IfExp):
            branch = node.body if self.value(node.test, locals_) else node.orelse
            return self.value(branch, locals_)
        if isinstance(node, ast.Call):
            return self.call(node.func.id, [self.value(arg, locals_) for arg in node.args])
        raise ValueError("Unknown expression.")


def sandbox_run(contributions, name, args):
    """Preview one function in the bounded interpreter with caller-chosen input."""
    funcs, _ = _program(contributions, resolve=True)
    if name not in funcs or not isinstance(args, (tuple, list)) or not 1 <= len(args) <= 6:
        raise ValueError("Select a defined function and one to six integer inputs.")
    return _Runner(funcs).call(name, args)


def _rubric(identifier, parts):
    body = "\n\n".join(parts)
    if identifier == "verse-cycle":
        stanzas = re.split(r"\n[ \t]*\n(?:[ \t]*\n)*", body.strip())
        if len(stanzas) < 2:
            raise ValueError("This verse cycle still needs a second stanza.")
        previous = None
        for i, stanza in enumerate(stanzas, 1):
            words = WORD.findall(stanza)
            if len([line for line in stanza.splitlines() if line.strip()]) < 4 or len(words) < 18:
                raise ValueError(f"Stanza {i} needs four lines and at least 18 words.")
            motifs = {w.casefold() for w in words if len(w) >= 4 and w.casefold() not in STOP_WORDS}
            if previous is not None and not previous.intersection(motifs):
                raise ValueError(f"Carry one image word from stanza {i-1} into stanza {i}.")
            previous = motifs
        return
    headings = {"field-guide": ("## Observe", "## Try", "## Check"),
                "two-perspectives": ("Voice I", "Voice II", "Afterword")}[identifier]
    sections = {}
    section = None
    for line in body.splitlines():
        heading = line.strip()
        if heading in headings:
            if heading in sections:
                raise ValueError(f"Use the heading {heading!r} only once.")
            section = heading
            sections[section] = []
        elif section is not None:
            sections[section].extend(WORD.findall(line))
    for heading in headings:
        if len(sections.get(heading, [])) < 18:
            raise ValueError(f"Supply the heading {heading!r} and at least 18 words under it.")
    if sum(map(len, sections.values())) < 75:
        raise ValueError("Develop the three sections to at least 75 words overall.")


def _export(kind, challenge_id, contributions, title, finished):
    spec = _record(kind, challenge_id)
    if not isinstance(title, str) or len(title) > 200 or any(ord(ch) < 32 for ch in title):
        raise ValueError("The title must be one line of at most 200 characters.")
    if kind == "code":
        funcs, source = _program(contributions, resolve=finished)
        if finished:
            for fn, (_, cases) in spec[2]:
                for args, expected in cases:
                    actual = _Runner(funcs).call(fn, args)
                    if actual != expected:
                        raise ValueError(f"{fn}{args} returned {actual!r}; the example expects {expected!r}.")
        return {"solution.py": source.encode("utf-8")}
    parts = [validate_contribution(kind, challenge_id, c) for c in _contributions(contributions)]
    if finished:
        _rubric(challenge_id, parts)
    label = _clean(title.strip() or spec[0], 200)
    header = "# " + label if spec[1] == "md" else label
    document = "\n\n".join([header, *parts]) + "\n"
    return {"document." + spec[1]: document.encode("utf-8")}


def export_draft(kind, challenge_id, contributions, title=""):
    """Return editable UTF-8 drafts, even while an exercise is incomplete."""
    return _export(kind, challenge_id, contributions, title, False)


def compose(kind, challenge_id, contributions, title=""):
    """Finish only when every published structural check or code example passes."""
    return _export(kind, challenge_id, contributions, title, True)
