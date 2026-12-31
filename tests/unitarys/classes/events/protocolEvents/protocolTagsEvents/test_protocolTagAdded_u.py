"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolTagsEvents.protocolTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolTagAdded
    target = ProtocolTarget()
    mothers = (ProtocolTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "protocolTagsEvent",
        "event": "protocol tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol tag added event",
        "classDescription": "class contained all basic information/functinality of a protocol tag added event"
    }