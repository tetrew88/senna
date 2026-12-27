"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolError
    target = ToolTarget()
