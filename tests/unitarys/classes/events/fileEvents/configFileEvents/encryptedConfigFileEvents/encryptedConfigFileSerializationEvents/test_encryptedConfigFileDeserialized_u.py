"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileSerializationEvents.encryptedConfigFileDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileDeserialized
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileDeserialized, ConfigFileDeserialized, EncryptedConfigFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedConfigFileSerializationEvent",
        "event": "encrypted config file deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file deserialized event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file deserialized event"
    }
