"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerComparisonErrors.networkServerComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_networkServerComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = NetworkServerComparisonError
    target = NetworkServerTarget()
    mothers = (ClassComparisonError, NetworkServerError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkServerComparisonError",
        "event": "network server comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network server comparison error",
        "classDescription": "class contained all basic information/functinality of all network server comparison error of the core"
    }
