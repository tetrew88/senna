"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileSerializationErrors.failedSerializeSecretKeyFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeSecretKeyFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeSecretKeyFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeSecretKeyFile
    target = SecretKeyFileTarget()
