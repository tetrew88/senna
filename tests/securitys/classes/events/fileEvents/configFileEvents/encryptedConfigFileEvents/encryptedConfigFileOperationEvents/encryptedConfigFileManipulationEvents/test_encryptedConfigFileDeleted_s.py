"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileOperationEvents.encryptedConfigFileManipulationEvents.encryptedConfigFileDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileDeleted
    target = EncryptedConfigFileTarget()
