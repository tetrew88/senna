"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileDirectory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSecretKeyFileDirectory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSecretKeyFileDirectory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSecretKeyFileDirectory
    target = SecretKeyFileTarget()
