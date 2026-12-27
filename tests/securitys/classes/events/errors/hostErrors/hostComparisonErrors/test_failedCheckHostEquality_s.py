"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostComparisonErrors.failedCheckHostEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHostEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHostEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHostEquality
    target = HostTarget()
