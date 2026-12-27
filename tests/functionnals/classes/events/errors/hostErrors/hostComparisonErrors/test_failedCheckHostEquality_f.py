"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostComparisonErrors.failedCheckHostEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHostEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHostEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHostEquality
    target = HostTarget()
