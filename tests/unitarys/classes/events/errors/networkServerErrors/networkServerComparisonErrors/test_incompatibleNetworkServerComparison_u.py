"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerComparisonErrors.incompatibleNetworkServerComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleNetworkServerComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleNetworkServerComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleNetworkServerComparison
    target = NetworkServerTarget()
    mothers = (NetworkServerComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkServerComparisonError",
        "event": "incompatible network server comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible network server comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible network server comparison error"
    }
