"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedCheckSecretKeyFileSymlink import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSecretKeyFileSymlink_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSecretKeyFileSymlink

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSecretKeyFileSymlink
    target = SecretKeyFileTarget()
