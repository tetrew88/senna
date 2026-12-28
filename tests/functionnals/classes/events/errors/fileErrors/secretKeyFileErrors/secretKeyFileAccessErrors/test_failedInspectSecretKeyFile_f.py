"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.failedInspectSecretKeyFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectSecretKeyFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectSecretKeyFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectSecretKeyFile
    target = SecretKeyFileTarget()
