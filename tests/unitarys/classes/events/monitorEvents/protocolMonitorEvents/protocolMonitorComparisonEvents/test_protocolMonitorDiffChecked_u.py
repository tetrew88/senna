"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorComparisonEvents.protocolMonitorDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_protocolMonitorDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ProtocolMonitorDiffChecked
    target = ProtocolMonitorTarget()
    mothers = (MonitorDiffChecked, ProtocolMonitorComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolMonitorComparisonEvent",
        "event": "protocol monitor diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol monitor diff checked event",
        "classDescription": "class contained all basic information/functinality of a protocol monitor diff checked event"
    }
