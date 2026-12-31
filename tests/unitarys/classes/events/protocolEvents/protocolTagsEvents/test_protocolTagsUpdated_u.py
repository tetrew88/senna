"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolTagsEvents.protocolTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolTagsUpdated
    target = ProtocolTarget()
    mothers = (ProtocolTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "protocolTagsEvent",
        "event": "protocol tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol tags updated event",
        "classDescription": "class contained all basic information/functinality of a protocol tags updated event"
    }