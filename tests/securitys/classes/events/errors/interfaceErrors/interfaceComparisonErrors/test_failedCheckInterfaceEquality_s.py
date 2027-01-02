"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceComparisonErrors.failedCheckInterfaceEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckInterfaceEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckInterfaceEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckInterfaceEquality
    target = InterfaceTarget()
