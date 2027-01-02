"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceComparisonErrors.interfaceComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceComparisonError
    target = InterfaceTarget()
