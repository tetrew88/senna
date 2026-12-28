"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedDisableSecretKeyFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableSecretKeyFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableSecretKeyFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableSecretKeyFile
    target = SecretKeyFileTarget()
