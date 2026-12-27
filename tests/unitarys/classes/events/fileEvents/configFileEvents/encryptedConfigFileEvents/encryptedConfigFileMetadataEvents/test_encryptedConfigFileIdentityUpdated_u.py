"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileIdentityUpdated
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileIdentityUpdated, ConfigFileIdentityUpdated, EncryptedConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "encryptedConfigFileMetadataEvent",
        "event": "encrypted config file identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file identity updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file identity updated event"
    }
