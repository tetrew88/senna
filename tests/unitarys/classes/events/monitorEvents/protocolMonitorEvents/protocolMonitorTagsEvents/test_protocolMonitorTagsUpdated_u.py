"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorTagsEvents.protocolMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorTagsUpdated
    target = ProtocolMonitorTarget()
    mothers = (MonitorTagsUpdated, ProtocolMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "protocolMonitorTagsEvent",
        "event": "protocol monitor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor tags updated event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor tags updated event"
    }
