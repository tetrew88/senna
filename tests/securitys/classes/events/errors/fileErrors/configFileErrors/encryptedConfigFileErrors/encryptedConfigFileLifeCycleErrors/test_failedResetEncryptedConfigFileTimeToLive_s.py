"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedResetEncryptedConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetEncryptedConfigFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetEncryptedConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetEncryptedConfigFileTimeToLive
    target = EncryptedConfigFileTarget()
