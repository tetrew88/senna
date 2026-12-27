"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolInactiveError
    target = ToolTarget()
