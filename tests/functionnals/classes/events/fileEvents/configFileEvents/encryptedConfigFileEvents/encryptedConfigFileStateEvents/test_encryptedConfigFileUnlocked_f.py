"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileUnlocked
    target = EncryptedConfigFileTarget()
