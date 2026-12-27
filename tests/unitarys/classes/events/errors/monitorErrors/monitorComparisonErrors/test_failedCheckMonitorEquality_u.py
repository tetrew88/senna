"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorComparisonErrors.failedCheckMonitorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckMonitorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMonitorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckMonitorEquality
    target = MonitorTarget()
    mothers = (MonitorComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "monitorComparisonError",
        "event": "failed check monitor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check monitor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check monitor equality error"
    }
