"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personComparisonErrors.failedCheckPersonDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPersonDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPersonDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPersonDiff
    target = PersonTarget()
