"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStorageEvents.protocolMonitorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorSaved
    target = ProtocolMonitorTarget()
    mothers = (MonitorSaved, ProtocolMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "protocolMonitorStorageEvent",
        "event": "protocol monitor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor saved event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor saved event"
    }
