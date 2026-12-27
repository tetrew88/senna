"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostComparisonErrors.failedCheckExternalHostEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckExternalHostEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckExternalHostEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckExternalHostEquality
    target = ExternalHostTarget()
