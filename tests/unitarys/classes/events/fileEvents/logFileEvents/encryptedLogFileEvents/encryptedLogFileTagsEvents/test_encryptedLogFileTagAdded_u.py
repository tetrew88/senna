"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileTagsEvents.encryptedLogFileTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileTagAdded
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileTagAdded, LogFileTagAdded, EncryptedLogFileTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "encryptedLogFileTagsEvent",
        "event": "encrypted log file tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file tag added event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file tag added event"
    }
