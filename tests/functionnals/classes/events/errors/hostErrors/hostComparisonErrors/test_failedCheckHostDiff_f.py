"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostComparisonErrors.failedCheckHostDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHostDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHostDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHostDiff
    target = HostTarget()
