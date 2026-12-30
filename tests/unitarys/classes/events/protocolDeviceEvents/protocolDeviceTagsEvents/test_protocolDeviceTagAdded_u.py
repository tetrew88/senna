"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceTagsEvents.protocolDeviceTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceTagAdded
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "protocolDeviceTagsEvent",
        "event": "protocol device tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device tag added event",
        "classDescription": "class contained all basic information/functinality of a protocol device tag added event"
    }