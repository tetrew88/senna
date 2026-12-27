"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileTagsEvents.encryptedFileTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileTagsEvent
    target = EncryptedFileTarget()
    mothers = (FileTagsEvent, EncryptedFileEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "encryptedFileTagsEvent",
        "event": "encrypted file tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file tags event",
        "classDescription": "class contained all basic information/functinality of an encrypted file tags event"
    }
