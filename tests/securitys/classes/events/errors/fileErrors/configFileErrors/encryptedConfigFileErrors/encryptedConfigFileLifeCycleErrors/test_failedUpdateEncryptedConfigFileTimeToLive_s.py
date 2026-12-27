"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedUpdateEncryptedConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedConfigFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedConfigFileTimeToLive
    target = EncryptedConfigFileTarget()
