"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileManipulationErrors.failedCopySecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCopySecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCopySecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCopySecretKeyFile
    target = SecretKeyFileTarget()
