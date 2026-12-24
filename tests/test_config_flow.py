"""The forms ask for the password in a password field.

Read from the source: Home Assistant is not installed for these tests.
"""

from __future__ import annotations

import ast
import pathlib
import unittest

SOURCE = (
    pathlib.Path(__file__).parent.parent
    / "custom_components"
    / "ariston_deos"
    / "config_flow.py"
).read_text()


class PasswordFields(unittest.TestCase):
    def test_every_password_field_is_masked(self) -> None:
        validators = [
            ast.unparse(value)
            for node in ast.walk(ast.parse(SOURCE))
            if isinstance(node, ast.Dict)
            for key, value in zip(node.keys, node.values, strict=True)
            if key is not None and "Required(CONF_PASSWORD" in ast.unparse(key)
        ]
        self.assertEqual(validators, ["PASSWORD_SELECTOR"] * 2)
        self.assertIn("type=TextSelectorType.PASSWORD", SOURCE)


if __name__ == "__main__":
    unittest.main()
