"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStorageErrors.failedSaveSecretKeyFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveSecretKeyFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveSecretKeyFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveSecretKeyFile
    target = SecretKeyFileTarget()
