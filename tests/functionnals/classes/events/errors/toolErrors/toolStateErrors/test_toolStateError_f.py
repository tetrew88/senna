"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolStateError
    target = ToolTarget()
