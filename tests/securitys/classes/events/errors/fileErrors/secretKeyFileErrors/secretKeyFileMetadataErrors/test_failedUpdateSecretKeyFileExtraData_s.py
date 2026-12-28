"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileMetadataErrors.failedUpdateSecretKeyFileExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSecretKeyFileExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSecretKeyFileExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSecretKeyFileExtraData
    target = SecretKeyFileTarget()
