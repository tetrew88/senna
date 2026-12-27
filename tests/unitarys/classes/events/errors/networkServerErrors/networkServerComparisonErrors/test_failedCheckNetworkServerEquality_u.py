"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerComparisonErrors.failedCheckNetworkServerEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckNetworkServerEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNetworkServerEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckNetworkServerEquality
    target = NetworkServerTarget()
    mothers = (NetworkServerComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkServerComparisonError",
        "event": "failed check network server equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check network server equality error",
        "classDescription": "class contained all basic information/functinality of a failed check network server equality error"
    }
