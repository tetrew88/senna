"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorUnlocked
    target = ProtocolMonitorTarget()
    mothers = (MonitorUnlocked, ProtocolMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolMonitorStateEvent",
        "event": "protocol monitor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor unlocked event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor unlocked event"
    }
