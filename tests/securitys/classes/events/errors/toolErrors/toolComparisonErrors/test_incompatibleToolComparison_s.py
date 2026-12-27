"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolComparisonErrors.incompatibleToolComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleToolComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleToolComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleToolComparison
    target = ToolTarget()
