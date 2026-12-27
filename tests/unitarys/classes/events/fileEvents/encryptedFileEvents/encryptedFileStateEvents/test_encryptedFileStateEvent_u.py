"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStateEvents.encryptedFileStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileStateEvent
    target = EncryptedFileTarget()
    mothers = (FileStateEvent, EncryptedFileEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "encryptedFileStateEvent",
        "event": "encrypted file state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file state event",
        "classDescription": "class contained all basic information/functinality of an encrypted file state event"
    }
