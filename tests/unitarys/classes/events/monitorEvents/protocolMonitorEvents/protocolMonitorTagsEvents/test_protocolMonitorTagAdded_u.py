"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorTagsEvents.protocolMonitorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorTagAdded
    target = ProtocolMonitorTarget()
    mothers = (MonitorTagAdded, ProtocolMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "protocolMonitorTagsEvent",
        "event": "protocol monitor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor tag added event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor tag added event"
    }
