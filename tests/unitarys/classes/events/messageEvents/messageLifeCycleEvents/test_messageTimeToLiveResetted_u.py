"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageTimeToLiveResetted
    target = MessageTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (MessageTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "messageLifeCycleEvent",
        "event": "message time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a message time to live resetted event"
    }
