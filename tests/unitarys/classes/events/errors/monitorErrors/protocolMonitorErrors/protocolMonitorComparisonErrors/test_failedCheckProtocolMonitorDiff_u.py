"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorComparisonErrors.failedCheckProtocolMonitorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckProtocolMonitorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProtocolMonitorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckProtocolMonitorDiff
    target = ProtocolMonitorTarget()
    mothers = (FailedCheckMonitorDiff, ProtocolMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolMonitorComparisonError",
        "event": "failed check protocol monitor diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check protocol monitor diff error",
        "classDescription": "class contained all basic information/functinality of a failed check protocol monitor diff error"
    }
