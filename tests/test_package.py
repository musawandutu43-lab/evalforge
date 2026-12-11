import evalforge


def test_evalforge_version():
    """Verify that EvalForge exposes the expected version."""
    assert evalforge.__version__ == "0.1.0"


def test_evalforge_package_imports():
    """Verify that the EvalForge package imports successfully."""
    assert evalforge is not None
