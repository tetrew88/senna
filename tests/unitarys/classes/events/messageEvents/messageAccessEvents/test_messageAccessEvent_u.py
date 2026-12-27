"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageAccessEvents.messageAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageAccessEvent
    target = MessageTarget()
    mothers = (ClassAccessEvent, MessageEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "messageAccessEvent",
        "event": "message access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message access event",
        "classDescription": "class contained all basic information/functinality of a message access event"
    }
