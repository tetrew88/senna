"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolPriorityError
    target = ToolTarget()
