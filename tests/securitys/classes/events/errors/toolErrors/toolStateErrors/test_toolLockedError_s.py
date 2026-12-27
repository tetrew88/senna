"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolLockedError
    target = ToolTarget()
