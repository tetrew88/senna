"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedUpdateSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSecretKeyFile
    target = SecretKeyFileTarget()
