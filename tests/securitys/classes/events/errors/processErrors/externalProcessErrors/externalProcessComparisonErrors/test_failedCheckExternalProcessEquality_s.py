"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessComparisonErrors.failedCheckExternalProcessEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckExternalProcessEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckExternalProcessEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckExternalProcessEquality
    target = ExternalProcessTarget()
