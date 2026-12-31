"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolTagsEvents.protocolTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolTagsEvent
    target = ProtocolTarget()
    mothers = (ClassTagsEvent, ProtocolEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "protocolTagsEvent",
        "event": "protocol tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol tags event",
        "classDescription": "class contained all basic information/functinality of a protocol tags event"
    }