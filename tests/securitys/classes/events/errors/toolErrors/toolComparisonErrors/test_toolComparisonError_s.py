"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolComparisonErrors.toolComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolComparisonError
    target = ToolTarget()
