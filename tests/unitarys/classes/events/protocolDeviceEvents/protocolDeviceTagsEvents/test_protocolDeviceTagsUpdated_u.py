"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceTagsEvents.protocolDeviceTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceTagsUpdated
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "protocolDeviceTagsEvent",
        "event": "protocol device tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device tags updated event",
        "classDescription": "class contained all basic information/functinality of a protocol device tags updated event"
    }