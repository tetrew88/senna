"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessComparisonErrors.failedCheckExternalProcessEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckExternalProcessEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckExternalProcessEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckExternalProcessEquality
    target = ExternalProcessTarget()
