"""extra import"""
import unittest

"""core imports"""
from classes.tools.graphicThemeTools.graphicThemeTool import *
from tests.commons.commonToolTests_s import *

class Test_graphicThemeTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the GraphicThemeTool

            heritage:
                CommonToolTests_s

            test list:
                CommonToolTests_s
                values of an unknown file
    """

    coreClass = GraphicThemeTool

    def setUp(self):
        self.lockedTool = GraphicThemeTool()

    def test_security_unknown_file(self):
        # only the values of a theme are taken: a file can not change the other attributes of the class
        theme = GraphicThemeTool.build_theme({"themeName": "a", "_id": 5, "id": 5, "readOnly": True, "extraData": {"a": 1}})
        assert (theme.id, theme.readOnly, theme.extraData) == (0, False, {})
