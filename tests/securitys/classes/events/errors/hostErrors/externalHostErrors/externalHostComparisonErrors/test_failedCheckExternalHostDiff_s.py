"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostComparisonErrors.failedCheckExternalHostDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckExternalHostDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckExternalHostDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckExternalHostDiff
    target = ExternalHostTarget()
