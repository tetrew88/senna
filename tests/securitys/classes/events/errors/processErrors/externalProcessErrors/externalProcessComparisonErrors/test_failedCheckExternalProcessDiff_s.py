"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessComparisonErrors.failedCheckExternalProcessDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckExternalProcessDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckExternalProcessDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckExternalProcessDiff
    target = ExternalProcessTarget()
