"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileSize import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSecretKeyFileSize_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSecretKeyFileSize

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSecretKeyFileSize
    target = SecretKeyFileTarget()
