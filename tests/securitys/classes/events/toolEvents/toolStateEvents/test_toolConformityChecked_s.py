"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolConformityChecked
    target = ToolTarget()
