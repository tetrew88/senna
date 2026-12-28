"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedCloneSecretKeyFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneSecretKeyFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneSecretKeyFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneSecretKeyFile
    target = SecretKeyFileTarget()
