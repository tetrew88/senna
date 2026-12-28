"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedActivateSecretKeyFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateSecretKeyFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateSecretKeyFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateSecretKeyFile
    target = SecretKeyFileTarget()
