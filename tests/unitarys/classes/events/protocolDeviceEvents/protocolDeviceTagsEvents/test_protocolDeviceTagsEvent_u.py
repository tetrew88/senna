"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceTagsEvents.protocolDeviceTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceTagsEvent
    target = ProtocolDeviceTarget()
    mothers = (ClassTagsEvent, ProtocolDeviceEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "protocolDeviceTagsEvent",
        "event": "protocol device tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device tags event",
        "classDescription": "class contained all basic information/functinality of a protocol device tags event"
    }