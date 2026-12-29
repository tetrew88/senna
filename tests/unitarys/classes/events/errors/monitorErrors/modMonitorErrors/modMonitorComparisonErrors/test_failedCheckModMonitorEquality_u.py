"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorComparisonErrors.failedCheckModMonitorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckModMonitorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckModMonitorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckModMonitorEquality
    target = ModMonitorTarget()
    mothers = (FailedCheckMonitorEquality, ModMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "modMonitorComparisonError",
        "event": "failed check mod monitor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check mod monitor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check mod monitor equality error"
    }
