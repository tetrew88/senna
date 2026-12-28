"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedCreateSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateSecretKeyFile
    target = SecretKeyFileTarget()
