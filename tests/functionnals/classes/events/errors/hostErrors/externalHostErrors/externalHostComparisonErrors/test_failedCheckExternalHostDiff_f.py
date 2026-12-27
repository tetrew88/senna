"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostComparisonErrors.failedCheckExternalHostDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckExternalHostDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckExternalHostDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckExternalHostDiff
    target = ExternalHostTarget()
