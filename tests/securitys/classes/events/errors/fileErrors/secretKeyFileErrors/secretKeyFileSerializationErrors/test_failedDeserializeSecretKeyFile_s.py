"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileSerializationErrors.failedDeserializeSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeSecretKeyFile
    target = SecretKeyFileTarget()
