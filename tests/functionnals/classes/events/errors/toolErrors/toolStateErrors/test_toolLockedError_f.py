"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolLockedError
    target = ToolTarget()
