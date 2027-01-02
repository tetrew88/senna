"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceComparisonErrors.failedCheckInterfaceDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckInterfaceDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckInterfaceDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckInterfaceDiff
    target = InterfaceTarget()
