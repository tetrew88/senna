"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStorageEvents.protocolMonitorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorLoaded
    target = ProtocolMonitorTarget()
    mothers = (MonitorLoaded, ProtocolMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "protocolMonitorStorageEvent",
        "event": "protocol monitor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor loaded event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor loaded event"
    }
