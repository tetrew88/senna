"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolReadOnlyError
    target = ToolTarget()
