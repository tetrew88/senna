"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolComparisonErrors.toolComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolComparisonError
    target = ToolTarget()
