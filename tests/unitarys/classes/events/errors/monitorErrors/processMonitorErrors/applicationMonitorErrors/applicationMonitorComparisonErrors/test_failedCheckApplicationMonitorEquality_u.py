"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorComparisonErrors.failedCheckApplicationMonitorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckApplicationMonitorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckApplicationMonitorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckApplicationMonitorEquality
    target = ApplicationMonitorTarget()
    mothers = (FailedCheckProcessMonitorEquality, ApplicationMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "applicationMonitorComparisonError",
        "event": "failed check application monitor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check application monitor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check application monitor equality error"
    }
