"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStorageEvents.messageUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageUnregistered
    target = MessageTarget()
    mothers = (MessageStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "messageStorageEvent",
        "event": "message unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message unregistered event",
        "classDescription": "class contained all basic information/functinality of a message unregistered event"
    }
