"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileSerializationEvents.encryptedConfigFileSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileSerialized
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileSerialized, ConfigFileSerialized, EncryptedConfigFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedConfigFileSerializationEvent",
        "event": "encrypted config file serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file serialized event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file serialized event"
    }
