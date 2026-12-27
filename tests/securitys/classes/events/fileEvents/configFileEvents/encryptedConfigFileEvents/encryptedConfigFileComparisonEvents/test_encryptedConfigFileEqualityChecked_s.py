"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileComparisonEvents.encryptedConfigFileEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileEqualityChecked
    target = EncryptedConfigFileTarget()
