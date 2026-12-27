"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileComparisonEvents.encryptedConfigFileEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileEqualityChecked
    target = EncryptedConfigFileTarget()
