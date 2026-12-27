"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileMetadataEvents.encryptedConfigFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileExtraDataUpdated
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileExtraDataUpdated, ConfigFileExtraDataUpdated, EncryptedConfigFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "encryptedConfigFileMetadataEvent",
        "event": "encrypted config file extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file extra data updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file extra data updated event"
    }
