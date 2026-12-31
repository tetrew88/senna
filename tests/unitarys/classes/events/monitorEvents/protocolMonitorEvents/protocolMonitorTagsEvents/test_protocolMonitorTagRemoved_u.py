"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorTagsEvents.protocolMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorTagRemoved
    target = ProtocolMonitorTarget()
    mothers = (MonitorTagRemoved, ProtocolMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "protocolMonitorTagsEvent",
        "event": "protocol monitor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor tag removed event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor tag removed event"
    }
