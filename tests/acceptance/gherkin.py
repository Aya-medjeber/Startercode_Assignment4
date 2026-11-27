"""Minimal Given/When/Then (Gherkin) runner used by the acceptance tests.

* Parses ``.feature`` files into scenarios.
* Matches each step against step definitions registered with ``@step``.
* ``And`` / ``But`` steps inherit the keyword of the previous step.

It has no third-party dependencies, so the acceptance tests run anywhere
pytest runs (no pytest-bdd/behave installation needed).
"""
import re
from dataclasses import dataclass, field
from pathlib import Path

KEYWORDS = ('Given', 'When', 'Then', 'And', 'But')
_REGISTRY = {'Given': [], 'When': [], 'Then': []}


@dataclass
class Step:
    keyword: str
    text: str


@dataclass
class Scenario:
    feature: str
    name: str
    steps: list = field(default_factory=list)


def step(keyword, pattern):
    """Register a step definition, e.g. ``@step('Given', r'a customer is (\\d+) years old')``."""
    def decorator(func):
        _REGISTRY[keyword].append((re.compile(f'^{pattern}$'), func))
        return func
    return decorator


def parse_feature(path):
    feature_name, scenarios, current, last_kw = '', [], None, None
    for raw in Path(path).read_text(encoding='utf-8').splitlines():
        line = raw.strip()
        if not line or line.startswith('#'):
            continue
        if line.startswith('Feature:'):
            feature_name = line[len('Feature:'):].strip()
        elif line.startswith('Scenario:'):
            current = Scenario(feature_name, line[len('Scenario:'):].strip())
            scenarios.append(current)
            last_kw = None
        elif current is not None and line.split(' ', 1)[0] in KEYWORDS:
            kw, text = line.split(' ', 1)
            if kw in ('And', 'But'):
                if last_kw is None:
                    raise ValueError(f'"{kw}" used before Given/When/Then: {line}')
                kw = last_kw
            last_kw = kw
            current.steps.append(Step(kw, text.strip()))
    return scenarios


def run_scenario(scenario, context):
    """Execute every step of a scenario against the shared context."""
    for st in scenario.steps:
        for regex, func in _REGISTRY[st.keyword]:
            match = regex.match(st.text)
            if match:
                func(context, *match.groups())
                break
        else:
            raise LookupError(f'No step definition for: {st.keyword} {st.text}')
