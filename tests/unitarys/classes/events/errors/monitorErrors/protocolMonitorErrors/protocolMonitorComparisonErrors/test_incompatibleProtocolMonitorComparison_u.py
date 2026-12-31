"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorComparisonErrors.incompatibleProtocolMonitorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleProtocolMonitorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleProtocolMonitorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleProtocolMonitorComparison
    target = ProtocolMonitorTarget()
    mothers = (IncompatibleMonitorComparison, ProtocolMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "protocolMonitorComparisonError",
        "event": "incompatible protocol monitor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible protocol monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible protocol monitor comparison error"
    }
