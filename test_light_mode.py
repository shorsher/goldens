"""Tests for light mode support in index.html."""

import re
import unittest
from pathlib import Path

HTML = (Path(__file__).parent / "index.html").read_text()


class TestLightModeCSS(unittest.TestCase):
    """Verify that CSS custom properties and light theme overrides exist."""

    def test_css_custom_properties_defined(self):
        """Dark theme variables must be declared in :root."""
        self.assertIn(":root {", HTML)
        for var in ["--bg", "--title-color", "--dog-color", "--subtitle-color"]:
            self.assertIn(var, HTML)

    def test_light_theme_selector_exists(self):
        """A [data-theme='light'] block must override the variables."""
        self.assertIn('[data-theme="light"]', HTML)

    def test_light_theme_has_light_background(self):
        """Light theme background should be a light color, not the dark one."""
        match = re.search(
            r'\[data-theme="light"\]\s*\{([^}]+)\}', HTML
        )
        self.assertIsNotNone(match, "Light theme CSS block not found")
        block = match.group(1)
        self.assertIn("--bg:", block)
        # The light bg value should NOT be the dark value
        self.assertNotIn("#0a0005", block)

    def test_prefers_color_scheme_media_query(self):
        """Must have a prefers-color-scheme: light media query."""
        self.assertIn("prefers-color-scheme: light", HTML)

    def test_body_uses_bg_variable(self):
        """Body background must reference var(--bg)."""
        self.assertRegex(HTML, r"body\s*\{[^}]*background:\s*var\(--bg\)")

    def test_title_uses_variable(self):
        """h1 color must reference var(--title-color)."""
        self.assertRegex(HTML, r"h1\s*\{[^}]*color:\s*var\(--title-color\)")

    def test_dog_uses_variable(self):
        """Dog elements must use CSS variables for color."""
        self.assertRegex(HTML, r"\.dog\s*\{[^}]*color:\s*var\(--dog-color\)")


class TestThemeToggle(unittest.TestCase):
    """Verify the toggle button and JS theme logic exist."""

    def test_toggle_button_present(self):
        """A theme toggle button must be in the HTML."""
        self.assertIn('id="themeToggle"', HTML)
        self.assertIn("theme-toggle", HTML)

    def test_toggle_has_aria_label(self):
        """Toggle button must have an aria-label for accessibility."""
        self.assertIn("aria-label=", HTML)

    def test_toggle_click_handler(self):
        """JS must add a click listener to the toggle."""
        self.assertIn("themeToggle.addEventListener", HTML)

    def test_localstorage_persistence(self):
        """Theme choice must be persisted to localStorage."""
        self.assertIn("localStorage.setItem", HTML)
        self.assertIn("localStorage.getItem", HTML)

    def test_data_theme_attribute_set(self):
        """JS must set data-theme attribute on documentElement."""
        self.assertIn('setAttribute(\'data-theme\'', HTML)

    def test_get_effective_theme_function(self):
        """A getEffectiveTheme function must exist."""
        self.assertIn("function getEffectiveTheme", HTML)

    def test_theme_aware_note_colors(self):
        """Note colors should vary based on theme."""
        self.assertIn("darkNoteColors", HTML)
        self.assertIn("lightNoteColors", HTML)


class TestToggleButtonCSS(unittest.TestCase):
    """Verify the toggle button is styled."""

    def test_toggle_css_class(self):
        self.assertIn(".theme-toggle", HTML)

    def test_toggle_uses_css_variables(self):
        self.assertIn("var(--toggle-bg)", HTML)
        self.assertIn("var(--toggle-color)", HTML)

    def test_toggle_is_fixed_position(self):
        """Button should be in a fixed position for easy access."""
        match = re.search(r"\.theme-toggle\s*\{([^}]+)\}", HTML)
        self.assertIsNotNone(match)
        self.assertIn("position: fixed", match.group(1))


if __name__ == "__main__":
    unittest.main()
