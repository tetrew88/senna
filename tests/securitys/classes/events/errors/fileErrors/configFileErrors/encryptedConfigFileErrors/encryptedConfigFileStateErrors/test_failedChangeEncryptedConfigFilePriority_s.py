"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedChangeEncryptedConfigFilePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeEncryptedConfigFilePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeEncryptedConfigFilePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeEncryptedConfigFilePriority
    target = EncryptedConfigFileTarget()
