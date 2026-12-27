"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileComparisonEvents.encryptedConfigFileDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileDiffChecked
    target = EncryptedConfigFileTarget()
