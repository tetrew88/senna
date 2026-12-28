"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFilePermissions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSecretKeyFilePermissions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSecretKeyFilePermissions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSecretKeyFilePermissions
    target = SecretKeyFileTarget()
