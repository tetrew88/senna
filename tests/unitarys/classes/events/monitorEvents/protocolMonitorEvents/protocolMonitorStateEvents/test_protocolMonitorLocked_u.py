"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorLocked
    target = ProtocolMonitorTarget()
    mothers = (MonitorLocked, ProtocolMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolMonitorStateEvent",
        "event": "protocol monitor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor locked event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor locked event"
    }
