"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileManipulationErrors.failedRenameSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenameSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenameSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenameSecretKeyFile
    target = SecretKeyFileTarget()
