"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorModificationDenied
    target = ProtocolMonitorTarget()
    mothers = (MonitorModificationDenied, ProtocolMonitorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "protocolMonitorStateEvent",
        "event": "protocol monitor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of protocol monitor modification denied event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor modification denied event"
    }
