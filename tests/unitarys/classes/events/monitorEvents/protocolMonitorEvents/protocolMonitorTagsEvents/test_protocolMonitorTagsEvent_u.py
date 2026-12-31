"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorTagsEvents.protocolMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorTagsEvent
    target = ProtocolMonitorTarget()
    mothers = (MonitorTagsEvent, ProtocolMonitorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "protocolMonitorTagsEvent",
        "event": "protocol monitor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor tags event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor tags event"
    }
