"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientComparisonErrors.failedCheckNetworkClientDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckNetworkClientDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNetworkClientDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckNetworkClientDiff
    target = NetworkClientTarget()
    mothers = (NetworkClientComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkClientComparisonError",
        "event": "failed check network client diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check network client diff error",
        "classDescription": "class contained all basic information/functinality of a failed check network client diff error"
    }
