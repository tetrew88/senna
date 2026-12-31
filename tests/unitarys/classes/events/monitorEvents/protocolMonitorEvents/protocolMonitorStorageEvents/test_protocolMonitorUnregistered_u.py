"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStorageEvents.protocolMonitorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorUnregistered
    target = ProtocolMonitorTarget()
    mothers = (MonitorUnregistered, ProtocolMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "protocolMonitorStorageEvent",
        "event": "protocol monitor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor unregistered event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor unregistered event"
    }
