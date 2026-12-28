"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modComparisonErrors.failedCheckModDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckModDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckModDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckModDiff
    target = ModTarget()
