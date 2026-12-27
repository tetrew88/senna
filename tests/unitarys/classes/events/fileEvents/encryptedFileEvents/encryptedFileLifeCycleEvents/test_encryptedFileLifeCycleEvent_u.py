"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileLifeCycleEvents.encryptedFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileLifeCycleEvent
    target = EncryptedFileTarget()
    mothers = (FileLifeCycleEvent, EncryptedFileEvent)
    defaultValues = {
        "eventType": "encryptedFileLifeCycleEvent",
        "event": "encrypted file life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file life cycle event",
        "classDescription": "class contained all basic information/functinality of an encrypted file life cycle event"
    }
