"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileUnlocked
    target = EncryptedConfigFileTarget()
