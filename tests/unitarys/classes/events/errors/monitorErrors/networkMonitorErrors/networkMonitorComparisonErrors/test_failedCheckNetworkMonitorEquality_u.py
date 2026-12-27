"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorComparisonErrors.failedCheckNetworkMonitorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckNetworkMonitorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNetworkMonitorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckNetworkMonitorEquality
    target = NetworkMonitorTarget()
    mothers = (FailedCheckMonitorEquality, NetworkMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkMonitorComparisonError",
        "event": "failed check network monitor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check network monitor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check network monitor equality error"
    }
