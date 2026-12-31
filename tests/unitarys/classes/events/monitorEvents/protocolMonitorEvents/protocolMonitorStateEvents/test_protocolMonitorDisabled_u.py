"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorDisabled
    target = ProtocolMonitorTarget()
    mothers = (MonitorDisabled, ProtocolMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolMonitorStateEvent",
        "event": "protocol monitor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor disabled event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor disabled event"
    }
