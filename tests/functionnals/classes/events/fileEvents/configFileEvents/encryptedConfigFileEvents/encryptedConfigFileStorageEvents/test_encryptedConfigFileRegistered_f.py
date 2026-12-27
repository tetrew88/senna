"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStorageEvents.encryptedConfigFileRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileRegistered
    target = EncryptedConfigFileTarget()
