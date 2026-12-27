"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAccessErrors.failedCheckExternalHostChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckExternalHostChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckExternalHostChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckExternalHostChecksum
    target = ExternalHostTarget()
