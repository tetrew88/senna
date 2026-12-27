"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileManipulationEvents.encryptedConfigFileCopied import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileCopied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileCopied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileCopied
    target = EncryptedConfigFileTarget()
