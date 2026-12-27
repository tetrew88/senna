"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileRequiredKeysUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileRequiredKeysUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileRequiredKeysUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileRequiredKeysUpdated
    target = EncryptedConfigFileTarget()
    mothers = (ConfigFileRequiredKeysUpdated, EncryptedConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "configRequiredKeys",
        "eventType": "encryptedConfigFileMetadataEvent",
        "event": "encrypted config file required keys updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file required keys updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file required keys updated event"
    }
