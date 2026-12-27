"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageTimeToLiveUpdated
    target = MessageTarget()
    mothers = (MessageLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "messageLifeCycleEvent",
        "event": "message time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message time to live updated event",
        "classDescription": "class contained all basic information/functinality of a message time to live updated event"
    }
