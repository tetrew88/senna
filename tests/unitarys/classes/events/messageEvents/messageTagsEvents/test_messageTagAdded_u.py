"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageTagsEvents.messageTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageTagAdded
    target = MessageTarget()
    mothers = (MessageTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "messageTagsEvent",
        "event": "message tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message tag added event",
        "classDescription": "class contained all basic information/functinality of a message tag added event"
    }
