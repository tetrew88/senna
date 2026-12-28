"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileMetadataErrors.failedUpdateSecretKeyFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSecretKeyFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSecretKeyFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSecretKeyFilePath
    target = SecretKeyFileTarget()
