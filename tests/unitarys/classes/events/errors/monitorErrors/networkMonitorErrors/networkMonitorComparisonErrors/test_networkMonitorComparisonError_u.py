"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorComparisonErrors.networkMonitorComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_networkMonitorComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the NetworkMonitorComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = NetworkMonitorComparisonError
    target = NetworkMonitorTarget()
    mothers = (MonitorComparisonError, NetworkMonitorError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkMonitorComparisonError",
        "event": "network monitor comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network monitor comparison error",
        "classDescription": "class contained all basic information/functinality of a network monitor comparison error"
    }
