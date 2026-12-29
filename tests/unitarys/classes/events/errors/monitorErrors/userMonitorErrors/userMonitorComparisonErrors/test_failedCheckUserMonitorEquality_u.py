"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorComparisonErrors.failedCheckUserMonitorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckUserMonitorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckUserMonitorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckUserMonitorEquality
    target = UserMonitorTarget()
    mothers = (FailedCheckMonitorEquality, UserMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userMonitorComparisonError",
        "event": "failed check user monitor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check user monitor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check user monitor equality error"
    }
