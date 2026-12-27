"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolInactiveError
    target = ToolTarget()
