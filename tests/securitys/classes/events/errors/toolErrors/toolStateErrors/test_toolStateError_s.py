"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolStateError
    target = ToolTarget()
