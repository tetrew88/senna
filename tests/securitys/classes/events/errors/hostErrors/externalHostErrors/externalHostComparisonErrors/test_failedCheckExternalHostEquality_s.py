"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostComparisonErrors.failedCheckExternalHostEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckExternalHostEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckExternalHostEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckExternalHostEquality
    target = ExternalHostTarget()
