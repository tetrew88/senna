"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationComparisonErrors.failedCheckPersonAuthorizationDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPersonAuthorizationDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPersonAuthorizationDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPersonAuthorizationDiff
    target = PersonAuthorizationTarget()
