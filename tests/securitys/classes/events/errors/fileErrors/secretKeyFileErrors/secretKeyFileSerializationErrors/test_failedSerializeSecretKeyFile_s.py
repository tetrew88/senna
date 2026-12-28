"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileSerializationErrors.failedSerializeSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeSecretKeyFile
    target = SecretKeyFileTarget()
