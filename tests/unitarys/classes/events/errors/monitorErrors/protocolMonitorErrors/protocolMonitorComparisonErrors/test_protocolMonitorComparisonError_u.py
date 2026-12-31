"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorComparisonErrors.protocolMonitorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_protocolMonitorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ProtocolMonitorComparisonError
    target = ProtocolMonitorTarget()
    mothers = (MonitorComparisonError, ProtocolMonitorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolMonitorComparisonError",
        "event": "protocol monitor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol monitor comparison error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor comparison error"
    }
