"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileMetadataEvents.encryptedFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileIdentityUpdated
    target = EncryptedFileTarget()
    mothers = (FileIdentityUpdated, EncryptedFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "encryptedFileMetadataEvent",
        "event": "encrypted file identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file identity updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted file identity updated event"
    }
