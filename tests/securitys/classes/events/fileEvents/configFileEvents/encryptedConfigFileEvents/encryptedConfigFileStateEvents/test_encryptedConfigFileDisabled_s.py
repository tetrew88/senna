"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileDisabled
    target = EncryptedConfigFileTarget()
