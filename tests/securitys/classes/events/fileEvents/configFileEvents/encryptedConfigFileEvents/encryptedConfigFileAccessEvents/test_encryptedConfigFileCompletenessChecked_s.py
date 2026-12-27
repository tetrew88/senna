"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileCompletenessChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileCompletenessChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileCompletenessChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileCompletenessChecked
    target = EncryptedConfigFileTarget()
