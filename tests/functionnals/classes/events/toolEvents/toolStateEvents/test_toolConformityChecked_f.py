"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolConformityChecked
    target = ToolTarget()
