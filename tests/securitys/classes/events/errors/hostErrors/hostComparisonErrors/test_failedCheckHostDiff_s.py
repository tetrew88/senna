"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostComparisonErrors.failedCheckHostDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHostDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHostDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHostDiff
    target = HostTarget()
