"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageTagsEvents.messageTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageTagsUpdated
    target = MessageTarget()
    mothers = (MessageTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "messageTagsEvent",
        "event": "message tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message tags updated event",
        "classDescription": "class contained all basic information/functinality of a message tags updated event"
    }
