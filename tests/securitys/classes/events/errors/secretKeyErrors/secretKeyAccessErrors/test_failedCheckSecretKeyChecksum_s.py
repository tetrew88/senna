"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAccessErrors.failedCheckSecretKeyChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSecretKeyChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSecretKeyChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSecretKeyChecksum
    target = SecretKeyTarget()
