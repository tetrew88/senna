"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedCreateSecretKeyFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateSecretKeyFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateSecretKeyFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateSecretKeyFile
    target = SecretKeyFileTarget()
