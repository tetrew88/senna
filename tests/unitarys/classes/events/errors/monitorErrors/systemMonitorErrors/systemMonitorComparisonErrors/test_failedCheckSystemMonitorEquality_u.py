"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorComparisonErrors.failedCheckSystemMonitorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckSystemMonitorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystemMonitorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckSystemMonitorEquality
    target = SystemMonitorTarget()
    mothers = (FailedCheckMonitorEquality, SystemMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemMonitorComparisonError",
        "event": "failed check system monitor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system monitor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check system monitor equality error"
    }
