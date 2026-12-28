"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.failedReadSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReadSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReadSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReadSecretKeyFile
    target = SecretKeyFileTarget()
