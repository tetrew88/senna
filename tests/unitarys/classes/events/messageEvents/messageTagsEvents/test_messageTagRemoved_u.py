"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageTagsEvents.messageTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageTagRemoved
    target = MessageTarget()
    mothers = (MessageTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "messageTagsEvent",
        "event": "message tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message tag removed event",
        "classDescription": "class contained all basic information/functinality of a message tag removed event"
    }
