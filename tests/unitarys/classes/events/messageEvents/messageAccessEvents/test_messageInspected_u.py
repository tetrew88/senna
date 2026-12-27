"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageAccessEvents.messageInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageInspected
    target = MessageTarget()
    mothers = (MessageAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "messageAccessEvent",
        "event": "message inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message inspected event",
        "classDescription": "class contained all basic information/functinality of a message inspected event"
    }
