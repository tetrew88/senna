"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.failedCheckSecretKeyFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSecretKeyFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSecretKeyFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSecretKeyFileChecksum
    target = SecretKeyFileTarget()
