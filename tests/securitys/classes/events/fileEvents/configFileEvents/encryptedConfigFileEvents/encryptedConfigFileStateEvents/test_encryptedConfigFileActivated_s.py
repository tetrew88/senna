"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileActivated
    target = EncryptedConfigFileTarget()
