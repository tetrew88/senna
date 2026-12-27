"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorComparisonErrors.incompatibleNetworkMonitorComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleNetworkMonitorComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleNetworkMonitorComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleNetworkMonitorComparison
    target = NetworkMonitorTarget()
    mothers = (IncompatibleMonitorComparison, NetworkMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkMonitorComparisonError",
        "event": "incompatible network monitor comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible network monitor comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible network monitor comparison error"
    }
