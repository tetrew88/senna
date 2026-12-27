"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileStateChanged
    target = EncryptedConfigFileTarget()
