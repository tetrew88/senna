"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorComparisonErrors.failedCheckApplicationMonitorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckApplicationMonitorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckApplicationMonitorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckApplicationMonitorDiff
    target = ApplicationMonitorTarget()
    mothers = (FailedCheckProcessMonitorDiff, ApplicationMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "applicationMonitorComparisonError",
        "event": "failed check application monitor diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check application monitor diff error",
        "classDescription": "class contained all basic information/functinality of a failed check application monitor diff error"
    }
