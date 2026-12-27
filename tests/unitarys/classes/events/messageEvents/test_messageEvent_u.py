"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageEvent
    target = MessageTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "messageEvent",
        "event": "message event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message event",
        "classDescription": "class contained all basic information/functinality of all message event of the core"
    }
