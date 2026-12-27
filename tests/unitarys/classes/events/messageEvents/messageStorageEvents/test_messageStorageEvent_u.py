"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStorageEvents.messageStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageStorageEvent
    target = MessageTarget()
    mothers = (ClassStorageEvent, MessageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "messageStorageEvent",
        "event": "message storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message storage event",
        "classDescription": "class contained all basic information/functinality of a message storage event"
    }
