"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStorageEvents.messageLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageLoaded
    target = MessageTarget()
    mothers = (MessageStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "messageStorageEvent",
        "event": "message loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message loaded event",
        "classDescription": "class contained all basic information/functinality of a message loaded event"
    }
