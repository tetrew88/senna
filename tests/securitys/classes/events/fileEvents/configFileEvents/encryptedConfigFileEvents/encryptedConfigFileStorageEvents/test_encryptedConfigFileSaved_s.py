"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStorageEvents.encryptedConfigFileSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileSaved
    target = EncryptedConfigFileTarget()
