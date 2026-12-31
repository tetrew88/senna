"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStorageEvents.protocolMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorStorageEvent
    target = ProtocolMonitorTarget()
    mothers = (MonitorStorageEvent, ProtocolMonitorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "protocolMonitorStorageEvent",
        "event": "protocol monitor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor storage event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor storage event"
    }
