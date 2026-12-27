"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.encryptedConfigFileExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileExpiredError
    target = EncryptedConfigFileTarget()
