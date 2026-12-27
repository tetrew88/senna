"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.failedCheckSystemComponentEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSystemComponentEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemComponentEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSystemComponentEquality
    target = SystemComponentTarget()
