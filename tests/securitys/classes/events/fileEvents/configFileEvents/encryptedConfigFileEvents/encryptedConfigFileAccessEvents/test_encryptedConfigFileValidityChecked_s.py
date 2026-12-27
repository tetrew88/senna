"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileValidityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileValidityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileValidityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileValidityChecked
    target = EncryptedConfigFileTarget()
