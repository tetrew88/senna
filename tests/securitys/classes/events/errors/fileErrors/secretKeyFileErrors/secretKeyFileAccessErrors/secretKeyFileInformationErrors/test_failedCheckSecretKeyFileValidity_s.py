"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedCheckSecretKeyFileValidity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSecretKeyFileValidity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSecretKeyFileValidity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSecretKeyFileValidity
    target = SecretKeyFileTarget()
