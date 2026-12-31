"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStorageEvents.protocolMonitorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorRegistered
    target = ProtocolMonitorTarget()
    mothers = (MonitorRegistered, ProtocolMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "protocolMonitorStorageEvent",
        "event": "protocol monitor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor registered event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor registered event"
    }
