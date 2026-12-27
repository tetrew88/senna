"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFilePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFilePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFilePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFilePriorityChanged
    target = EncryptedConfigFileTarget()
