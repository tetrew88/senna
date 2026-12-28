"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFileExtension import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSecretKeyFileExtension_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSecretKeyFileExtension

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSecretKeyFileExtension
    target = SecretKeyFileTarget()
