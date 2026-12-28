"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedCloneSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneSecretKeyFile
    target = SecretKeyFileTarget()
