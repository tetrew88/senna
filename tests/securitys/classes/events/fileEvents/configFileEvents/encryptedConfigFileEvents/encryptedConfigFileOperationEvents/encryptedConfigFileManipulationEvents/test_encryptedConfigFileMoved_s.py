"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileManipulationEvents.encryptedConfigFileMoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileMoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileMoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileMoved
    target = EncryptedConfigFileTarget()
