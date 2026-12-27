"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileSourceNameUpdated
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileSourceNameUpdated, ConfigFileSourceNameUpdated, EncryptedConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "encryptedConfigFileMetadataEvent",
        "event": "encrypted config file source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file source name updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file source name updated event"
    }
