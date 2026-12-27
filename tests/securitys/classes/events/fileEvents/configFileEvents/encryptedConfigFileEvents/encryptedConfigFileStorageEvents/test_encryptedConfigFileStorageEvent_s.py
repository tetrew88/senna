"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStorageEvents.encryptedConfigFileStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileStorageEvent
    target = EncryptedConfigFileTarget()
