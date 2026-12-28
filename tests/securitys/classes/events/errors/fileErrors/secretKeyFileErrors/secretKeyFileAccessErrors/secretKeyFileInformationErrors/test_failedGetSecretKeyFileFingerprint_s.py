"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileFingerprint import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSecretKeyFileFingerprint_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSecretKeyFileFingerprint

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSecretKeyFileFingerprint
    target = SecretKeyFileTarget()
