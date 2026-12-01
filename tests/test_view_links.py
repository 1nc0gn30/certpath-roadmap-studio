"""Tests for Shareable Studio View Links (v2.8.0).

Pins the ?view= contract between the copy control, the one-shot applier, the
allowlist, the delegated click wiring, the real tab/panel IDs in
public/index.html, plus the 2.8.0 release version pins.
"""

from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HTML = (REPO / "public" / "index.html").read_text()


def test_share_button_present_and_delegated():
    assert 'id="copy-view-link-btn"' in HTML
    assert 'aria-label="Copy shareable link to this view"' in HTML
    assert "onclick=\"copyViewLink(this)\"" in HTML


def test_oneshot_applier():
    assert "function applyViewFromURL()" in HTML
    assert "function copyViewLink(" in HTML
    assert "__viewLinkConsumed" in HTML
    assert "applyViewFromURL();" in HTML


def test_view_allowlisted_not_freeform():
    assert "CERT_VIEWS.includes(m)" in HTML
    assert "CERT_VIEWS.includes(currentView)" in HTML


def test_no_new_innerhtml_sinks():
    # Only the 2 pre-existing static uses remain; link code uses
    # textContent/switchView only.
    assert HTML.count("innerHTML") == 2


def test_serialized_ids_exist_in_html():
    for vid in ("dag", "planner", "roi", "velocity", "compare"):
        assert f'id="tab-{vid}"' in HTML, f"missing tab {vid}"
        assert f'id="view-{vid}"' in HTML, f"missing panel {vid}"


def test_version_pinned():
    assert "CertPath Roadmap Studio v2.8.0" in HTML
    assert "2.7.0" not in HTML
    assert '"version": "2.8.0"' in (REPO / "package.json").read_text()
