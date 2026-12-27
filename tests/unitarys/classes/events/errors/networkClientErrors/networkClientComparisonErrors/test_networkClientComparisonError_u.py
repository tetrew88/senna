"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientComparisonErrors.networkClientComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_networkClientComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = NetworkClientComparisonError
    target = NetworkClientTarget()
    mothers = (ClassComparisonError, NetworkClientError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkClientComparisonError",
        "event": "network client comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network client comparison error",
        "classDescription": "class contained all basic information/functinality of all network client comparison error of the core"
    }
