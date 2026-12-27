"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileIdentityUpdated
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileIdentityUpdated, LogFileIdentityUpdated, EncryptedLogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "encryptedLogFileMetadataEvent",
        "event": "encrypted log file identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file identity updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file identity updated event"
    }
