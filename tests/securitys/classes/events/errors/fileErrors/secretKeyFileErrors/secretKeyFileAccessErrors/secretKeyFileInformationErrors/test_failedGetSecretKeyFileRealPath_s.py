"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileRealPath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSecretKeyFileRealPath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSecretKeyFileRealPath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSecretKeyFileRealPath
    target = SecretKeyFileTarget()
