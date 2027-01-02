"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceComparisonErrors.incompatibleInterfaceComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleInterfaceComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleInterfaceComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleInterfaceComparison
    target = InterfaceTarget()
