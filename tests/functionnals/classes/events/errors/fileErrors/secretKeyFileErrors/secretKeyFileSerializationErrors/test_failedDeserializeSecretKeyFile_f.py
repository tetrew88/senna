"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileSerializationErrors.failedDeserializeSecretKeyFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeSecretKeyFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeSecretKeyFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeSecretKeyFile
    target = SecretKeyFileTarget()
