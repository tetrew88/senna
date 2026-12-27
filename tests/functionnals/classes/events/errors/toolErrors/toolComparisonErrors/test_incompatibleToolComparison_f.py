"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolComparisonErrors.incompatibleToolComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleToolComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleToolComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleToolComparison
    target = ToolTarget()
