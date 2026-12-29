"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorComparisonErrors.failedCheckEventMonitorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckEventMonitorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEventMonitorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckEventMonitorEquality
    target = EventMonitorTarget()
    mothers = (FailedCheckMonitorEquality, EventMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "eventMonitorComparisonError",
        "event": "failed check event monitor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check event monitor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check event monitor equality error"
    }
