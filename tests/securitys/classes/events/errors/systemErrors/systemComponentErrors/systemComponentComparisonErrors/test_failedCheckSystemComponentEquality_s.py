"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.failedCheckSystemComponentEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemComponentEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemComponentEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemComponentEquality
    target = SystemComponentTarget()
