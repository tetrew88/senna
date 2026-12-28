"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedUpdateSecretKeyFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSecretKeyFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSecretKeyFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSecretKeyFile
    target = SecretKeyFileTarget()
