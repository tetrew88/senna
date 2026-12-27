"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientComparisonErrors.failedCheckNetworkClientEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckNetworkClientEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNetworkClientEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckNetworkClientEquality
    target = NetworkClientTarget()
    mothers = (NetworkClientComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkClientComparisonError",
        "event": "failed check network client equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check network client equality error",
        "classDescription": "class contained all basic information/functinality of a failed check network client equality error"
    }
