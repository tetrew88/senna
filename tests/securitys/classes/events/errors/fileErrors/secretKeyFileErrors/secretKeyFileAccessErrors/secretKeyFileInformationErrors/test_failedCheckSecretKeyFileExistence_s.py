"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedCheckSecretKeyFileExistence import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSecretKeyFileExistence_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSecretKeyFileExistence

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSecretKeyFileExistence
    target = SecretKeyFileTarget()
