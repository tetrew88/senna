"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessComparisonErrors.failedCheckExternalProcessDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckExternalProcessDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckExternalProcessDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckExternalProcessDiff
    target = ExternalProcessTarget()
