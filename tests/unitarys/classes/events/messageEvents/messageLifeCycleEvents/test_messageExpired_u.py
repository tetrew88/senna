"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageExpired
    target = MessageTarget()
    mothers = (MessageLifeCycleEvent,)
    defaultValues = {
        "eventType": "messageLifeCycleEvent",
        "event": "message expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message expired event",
        "classDescription": "class contained all basic information/functinality of a message expired event"
    }
