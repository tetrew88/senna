"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorComparisonErrors.failedCheckUserMonitorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckUserMonitorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckUserMonitorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckUserMonitorDiff
    target = UserMonitorTarget()
    mothers = (FailedCheckMonitorDiff, UserMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userMonitorComparisonError",
        "event": "failed check user monitor diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check user monitor diff error",
        "classDescription": "class contained all basic information/functinality of a failed check user monitor diff error"
    }
