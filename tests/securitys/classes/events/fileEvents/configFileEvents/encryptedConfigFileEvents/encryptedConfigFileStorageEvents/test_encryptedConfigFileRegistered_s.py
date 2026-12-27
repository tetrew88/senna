"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStorageEvents.encryptedConfigFileRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileRegistered
    target = EncryptedConfigFileTarget()
