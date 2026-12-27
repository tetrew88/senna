"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileSerializationEvents.encryptedConfigFileSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileSerialized
    target = EncryptedConfigFileTarget()
