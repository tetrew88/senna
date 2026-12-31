"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorConformityChecked
    target = ProtocolMonitorTarget()
    mothers = (MonitorConformityChecked, ProtocolMonitorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolMonitorStateEvent",
        "event": "protocol monitor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor conformity checked event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor conformity checked event"
    }
