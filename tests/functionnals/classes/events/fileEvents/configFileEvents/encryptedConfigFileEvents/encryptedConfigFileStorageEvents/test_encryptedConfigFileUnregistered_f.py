"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStorageEvents.encryptedConfigFileUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileUnregistered
    target = EncryptedConfigFileTarget()
