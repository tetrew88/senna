"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSecretKeyFileName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSecretKeyFileName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSecretKeyFileName
    target = SecretKeyFileTarget()
