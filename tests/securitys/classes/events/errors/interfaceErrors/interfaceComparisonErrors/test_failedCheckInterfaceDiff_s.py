"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceComparisonErrors.failedCheckInterfaceDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckInterfaceDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckInterfaceDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckInterfaceDiff
    target = InterfaceTarget()
