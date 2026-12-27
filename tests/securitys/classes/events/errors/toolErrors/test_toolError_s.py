"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolError import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolError
    target = ToolTarget()
