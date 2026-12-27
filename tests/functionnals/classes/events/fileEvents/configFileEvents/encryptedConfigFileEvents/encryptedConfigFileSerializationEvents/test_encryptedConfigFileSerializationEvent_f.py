"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileSerializationEvents.encryptedConfigFileSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileSerializationEvent
    target = EncryptedConfigFileTarget()
