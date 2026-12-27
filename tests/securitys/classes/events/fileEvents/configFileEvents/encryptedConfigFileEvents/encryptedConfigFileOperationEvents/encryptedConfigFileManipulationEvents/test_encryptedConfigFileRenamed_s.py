"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileManipulationEvents.encryptedConfigFileRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileRenamed
    target = EncryptedConfigFileTarget()
