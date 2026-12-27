"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageMetadataEvents.messageMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageMetadataEvent
    target = MessageTarget()
    mothers = (ClassMetadataEvent, MessageEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "messageMetadataEvent",
        "event": "message metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message metadata event",
        "classDescription": "class contained all basic information/functinality of a message metadata event"
    }
