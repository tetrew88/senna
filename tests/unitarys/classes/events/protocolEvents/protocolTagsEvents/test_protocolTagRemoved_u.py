"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolTagsEvents.protocolTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolTagRemoved
    target = ProtocolTarget()
    mothers = (ProtocolTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "protocolTagsEvent",
        "event": "protocol tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol tag removed event",
        "classDescription": "class contained all basic information/functinality of a protocol tag removed event"
    }