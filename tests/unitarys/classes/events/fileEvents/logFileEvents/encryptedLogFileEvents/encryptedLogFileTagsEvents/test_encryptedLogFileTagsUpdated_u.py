"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileTagsEvents.encryptedLogFileTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileTagsUpdated
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileTagsUpdated, LogFileTagsUpdated, EncryptedLogFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "encryptedLogFileTagsEvent",
        "event": "encrypted log file tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file tags updated event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file tags updated event"
    }
