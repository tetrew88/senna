"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStorageEvents.encryptedConfigFileLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileLoaded
    target = EncryptedConfigFileTarget()
