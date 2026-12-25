"""Tests for the generator module."""

from readme_ai.generator import ReadmeGenerator


def test_build_markdown() -> None:
    """Verify JSON dictionary sections are stitched into Markdown clean headings."""
    data = {
        "overview": "# Awesome Project\nThis is a cool project.",
        "features": "- Feature A\n- Feature B",
        "installation": "pip install awesome",
        "usage": "awesome --run",
        "api": "N/A",  # Should be skipped
        "license": "MIT License",
    }

    markdown = ReadmeGenerator._build_markdown(data)

    assert "# Awesome Project" in markdown
    assert "## ✨ Features" in markdown
    assert "## 🚀 Installation" in markdown
    assert "## 📖 Usage" in markdown
    assert "## 🔌 API Reference" not in markdown
    assert "## 📄 License" in markdown


def test_strip_markdown_fences() -> None:
    """Verify leading/trailing markdown code fences are removed."""
    fenced = '```json\n{"overview": "# Hi"}\n```'
    assert ReadmeGenerator._strip_markdown_fences(fenced) == '{"overview": "# Hi"}'


def test_generator_reads_model_override_from_env(monkeypatch) -> None:
    """Verify ANTHROPIC_MODEL env var is read at instantiation time."""
    monkeypatch.setenv("ANTHROPIC_MODEL", "claude-test-model")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-placeholder-not-real")
    gen = ReadmeGenerator()
    assert gen.model == "claude-test-model"
