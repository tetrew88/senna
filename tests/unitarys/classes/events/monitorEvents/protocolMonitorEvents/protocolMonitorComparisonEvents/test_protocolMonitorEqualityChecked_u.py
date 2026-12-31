"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorComparisonEvents.protocolMonitorEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_protocolMonitorEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ProtocolMonitorEqualityChecked
    target = ProtocolMonitorTarget()
    mothers = (MonitorEqualityChecked, ProtocolMonitorComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolMonitorComparisonEvent",
        "event": "protocol monitor equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor equality checked event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor equality checked event"
    }
