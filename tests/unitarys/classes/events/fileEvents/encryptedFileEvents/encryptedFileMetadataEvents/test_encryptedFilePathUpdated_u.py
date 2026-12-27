"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFilePathUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFilePathUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFilePathUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFilePathUpdated
    target = EncryptedFileTarget()
    mothers = (FilePathUpdated, EncryptedFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "filePath",
        "eventType": "encryptedFileMetadataEvent",
        "event": "encrypted file path updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file path updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted file path updated event"
    }
