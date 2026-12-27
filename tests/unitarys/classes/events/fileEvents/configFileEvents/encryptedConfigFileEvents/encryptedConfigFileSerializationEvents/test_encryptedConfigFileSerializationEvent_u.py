"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileSerializationEvents.encryptedConfigFileSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileSerializationEvent
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileSerializationEvent, ConfigFileSerializationEvent, EncryptedConfigFileEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedConfigFileSerializationEvent",
        "event": "encrypted config file serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file serialization event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file serialization event"
    }
