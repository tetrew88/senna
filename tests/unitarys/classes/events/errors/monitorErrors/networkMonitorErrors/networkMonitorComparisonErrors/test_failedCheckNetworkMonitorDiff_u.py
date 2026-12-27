"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorComparisonErrors.failedCheckNetworkMonitorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckNetworkMonitorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNetworkMonitorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckNetworkMonitorDiff
    target = NetworkMonitorTarget()
    mothers = (FailedCheckMonitorDiff, NetworkMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkMonitorComparisonError",
        "event": "failed check network monitor diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check network monitor diff error",
        "classDescription": "class contained all basic information/functinality of a failed check network monitor diff error"
    }
