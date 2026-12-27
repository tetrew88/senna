"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileMetadataEvents.encryptedLogFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileExtraDataUpdated
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileExtraDataUpdated, LogFileExtraDataUpdated, EncryptedLogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "encryptedLogFileMetadataEvent",
        "event": "encrypted log file extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file extra data updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file extra data updated event"
    }
