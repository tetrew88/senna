"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceComparisonErrors.incompatibleInterfaceComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleInterfaceComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleInterfaceComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleInterfaceComparison
    target = InterfaceTarget()
