"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageInitialized
    target = MessageTarget()
    mothers = (MessageLifeCycleEvent,)
    defaultValues = {
        "eventType": "messageLifeCycleEvent",
        "event": "message initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message initialized event",
        "classDescription": "class contained all basic information/functinality of a message initialized event"
    }
