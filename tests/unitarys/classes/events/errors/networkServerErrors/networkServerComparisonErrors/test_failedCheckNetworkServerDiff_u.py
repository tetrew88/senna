"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerComparisonErrors.failedCheckNetworkServerDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckNetworkServerDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckNetworkServerDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckNetworkServerDiff
    target = NetworkServerTarget()
    mothers = (NetworkServerComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "networkServerComparisonError",
        "event": "failed check network server diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check network server diff error",
        "classDescription": "class contained all basic information/functinality of a failed check network server diff error"
    }
