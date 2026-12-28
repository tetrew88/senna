"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileManipulationErrors.failedDeleteSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeleteSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeleteSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeleteSecretKeyFile
    target = SecretKeyFileTarget()
