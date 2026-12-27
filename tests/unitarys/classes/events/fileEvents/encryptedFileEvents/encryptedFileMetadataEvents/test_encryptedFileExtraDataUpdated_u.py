"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileExtraDataUpdated
    target = EncryptedFileTarget()
    mothers = (FileExtraDataUpdated, EncryptedFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "encryptedFileMetadataEvent",
        "event": "encrypted file extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file extra data updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted file extra data updated event"
    }
