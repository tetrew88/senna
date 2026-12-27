"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedUpdateEncryptedConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedConfigFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedConfigFileTimeToLive
    target = EncryptedConfigFileTarget()
