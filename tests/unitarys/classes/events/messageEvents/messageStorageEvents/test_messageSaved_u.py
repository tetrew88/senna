"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStorageEvents.messageSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageSaved
    target = MessageTarget()
    mothers = (MessageStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "messageStorageEvent",
        "event": "message saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message saved event",
        "classDescription": "class contained all basic information/functinality of a message saved event"
    }
