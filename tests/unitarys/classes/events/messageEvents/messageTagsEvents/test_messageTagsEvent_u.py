"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageTagsEvents.messageTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageTagsEvent
    target = MessageTarget()
    mothers = (ClassTagsEvent, MessageEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "messageTagsEvent",
        "event": "message tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message tags event",
        "classDescription": "class contained all basic information/functinality of a message tags event"
    }
