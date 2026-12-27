"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileSerializationEvents.encryptedConfigFileSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileSerializationEvent
    target = EncryptedConfigFileTarget()
