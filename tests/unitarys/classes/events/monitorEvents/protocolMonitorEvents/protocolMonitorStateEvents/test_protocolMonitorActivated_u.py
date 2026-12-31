"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorActivated
    target = ProtocolMonitorTarget()
    mothers = (MonitorActivated, ProtocolMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolMonitorStateEvent",
        "event": "protocol monitor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor activated event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor activated event"
    }
