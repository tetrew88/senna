"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileManipulationErrors.failedMoveSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedMoveSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedMoveSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedMoveSecretKeyFile
    target = SecretKeyFileTarget()
