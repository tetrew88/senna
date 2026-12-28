"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedGetSecretKeyFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSecretKeyFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSecretKeyFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSecretKeyFilePath
    target = SecretKeyFileTarget()
