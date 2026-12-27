"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedResetEncryptedConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetEncryptedConfigFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetEncryptedConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetEncryptedConfigFileTimeToLive
    target = EncryptedConfigFileTarget()
