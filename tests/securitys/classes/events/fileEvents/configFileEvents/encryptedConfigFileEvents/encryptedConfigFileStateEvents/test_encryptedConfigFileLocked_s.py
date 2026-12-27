"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileLocked
    target = EncryptedConfigFileTarget()
