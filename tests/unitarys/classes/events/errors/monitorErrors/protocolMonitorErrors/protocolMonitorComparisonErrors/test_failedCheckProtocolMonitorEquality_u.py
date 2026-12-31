"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorComparisonErrors.failedCheckProtocolMonitorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckProtocolMonitorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProtocolMonitorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckProtocolMonitorEquality
    target = ProtocolMonitorTarget()
    mothers = (FailedCheckMonitorEquality, ProtocolMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolMonitorComparisonError",
        "event": "failed check protocol monitor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check protocol monitor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check protocol monitor equality error"
    }
