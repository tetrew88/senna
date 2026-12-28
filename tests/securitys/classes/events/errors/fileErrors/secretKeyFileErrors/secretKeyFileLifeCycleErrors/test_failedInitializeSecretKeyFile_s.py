"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedInitializeSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeSecretKeyFile
    target = SecretKeyFileTarget()
