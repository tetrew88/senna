"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageLifeCycleEvent
    target = MessageTarget()
    mothers = (ClassLifeCycleEvent, MessageEvent)
    defaultValues = {
        "eventType": "messageLifeCycleEvent",
        "event": "message life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message life cycle event",
        "classDescription": "class contained all basic information/functinality of a message life cycle event"
    }
