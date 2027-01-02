"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceComparisonErrors.interfaceComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceComparisonError
    target = InterfaceTarget()
