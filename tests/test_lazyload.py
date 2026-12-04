import pytest
import web.lazyload as mod

CASES = [
    ("lzy_ratio_reserve", (1,)),
    ("lzy_visible_cancel", (1,)),
    ("lzy_cache_reuse", (1,)),
    ("lzy_retry_placeholder", (1,)),
    ("lzy_theme_color", (1,)),
    ("lzy_scroll_anchor", (1,)),
    ("load_lazyload", (1,)),
    ("build_lazyload", (1,)),
    ("render_lazyload", (1,)),
    ("validate_lazyload", (1,)),
    ("metrics_lazyload", (1,)),
    ("audit_lazyload", (1,)),
    ("fallback_lazyload", (1,)),
    ("determinism_lazyload", (1,)),
    ("replay_lazyload", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
