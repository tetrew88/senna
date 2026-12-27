"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.encryptedConfigFileLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileLifeCycleError
    target = EncryptedConfigFileTarget()
