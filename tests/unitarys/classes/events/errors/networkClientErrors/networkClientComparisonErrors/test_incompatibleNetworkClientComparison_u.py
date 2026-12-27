"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientComparisonErrors.incompatibleNetworkClientComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleNetworkClientComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleNetworkClientComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleNetworkClientComparison
    target = NetworkClientTarget()
    mothers = (NetworkClientComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkClientComparisonError",
        "event": "incompatible network client comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible network client comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible network client comparison error"
    }
