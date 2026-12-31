"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorComparisonEvents.protocolMonitorComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_protocolMonitorComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProtocolMonitorComparisonEvent
    target = ProtocolMonitorTarget()
    mothers = (MonitorComparisonEvent, ProtocolMonitorEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolMonitorComparisonEvent",
        "event": "protocol monitor comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor comparison event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor comparison event"
    }
