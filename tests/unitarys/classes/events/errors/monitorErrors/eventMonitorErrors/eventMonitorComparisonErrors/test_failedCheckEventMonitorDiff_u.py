"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorComparisonErrors.failedCheckEventMonitorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckEventMonitorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEventMonitorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckEventMonitorDiff
    target = EventMonitorTarget()
    mothers = (FailedCheckMonitorDiff, EventMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "eventMonitorComparisonError",
        "event": "failed check event monitor diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check event monitor diff error",
        "classDescription": "class contained all basic information/functinality of a failed check event monitor diff error"
    }
