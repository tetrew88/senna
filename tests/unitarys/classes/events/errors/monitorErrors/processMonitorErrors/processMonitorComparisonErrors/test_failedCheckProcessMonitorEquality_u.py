"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorComparisonErrors.failedCheckProcessMonitorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckProcessMonitorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProcessMonitorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckProcessMonitorEquality
    target = ProcessMonitorTarget()
    mothers = (FailedCheckMonitorEquality, ProcessMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "processMonitorComparisonError",
        "event": "failed check process monitor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check process monitor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check process monitor equality error"
    }
