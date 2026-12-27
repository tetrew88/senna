"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageCreated
    target = MessageTarget()
    mothers = (MessageLifeCycleEvent,)
    defaultValues = {
        "eventType": "messageLifeCycleEvent",
        "event": "message created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message created event",
        "classDescription": "class contained all basic information/functinality of a message created event"
    }
