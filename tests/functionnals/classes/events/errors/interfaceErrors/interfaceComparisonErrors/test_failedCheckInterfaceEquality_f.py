"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceComparisonErrors.failedCheckInterfaceEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckInterfaceEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckInterfaceEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckInterfaceEquality
    target = InterfaceTarget()
