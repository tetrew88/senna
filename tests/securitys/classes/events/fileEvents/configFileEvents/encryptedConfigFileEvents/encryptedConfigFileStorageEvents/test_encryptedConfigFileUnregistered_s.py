"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStorageEvents.encryptedConfigFileUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileUnregistered
    target = EncryptedConfigFileTarget()
