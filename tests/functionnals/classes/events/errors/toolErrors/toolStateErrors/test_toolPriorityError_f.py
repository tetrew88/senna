"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolPriorityError
    target = ToolTarget()
