"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileConformityChecked
    target = EncryptedConfigFileTarget()
