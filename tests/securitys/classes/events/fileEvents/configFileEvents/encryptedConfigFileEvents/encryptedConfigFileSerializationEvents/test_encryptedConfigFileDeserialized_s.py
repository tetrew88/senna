"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileSerializationEvents.encryptedConfigFileDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileDeserialized
    target = EncryptedConfigFileTarget()
