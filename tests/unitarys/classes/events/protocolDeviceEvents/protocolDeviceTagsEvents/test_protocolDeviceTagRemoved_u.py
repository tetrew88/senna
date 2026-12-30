"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceTagsEvents.protocolDeviceTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceTagRemoved
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "protocolDeviceTagsEvent",
        "event": "protocol device tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device tag removed event",
        "classDescription": "class contained all basic information/functinality of a protocol device tag removed event"
    }