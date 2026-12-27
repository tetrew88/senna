"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.encryptedConfigFileExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileExpiredError
    target = EncryptedConfigFileTarget()
