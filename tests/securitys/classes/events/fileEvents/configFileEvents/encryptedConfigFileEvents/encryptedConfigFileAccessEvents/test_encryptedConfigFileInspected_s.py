"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileAccessEvents.encryptedConfigFileInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileInspected
    target = EncryptedConfigFileTarget()
