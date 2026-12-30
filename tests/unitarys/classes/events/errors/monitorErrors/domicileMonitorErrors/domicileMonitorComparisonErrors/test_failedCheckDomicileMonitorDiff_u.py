"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorComparisonErrors.failedCheckDomicileMonitorDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckDomicileMonitorDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckDomicileMonitorDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckDomicileMonitorDiff
    target = DomicileMonitorTarget()
    mothers = (FailedCheckMonitorDiff, DomicileMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "domicileMonitorComparisonError",
        "event": "failed check domicile monitor diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check domicile monitor diff error",
        "classDescription": "class contained all basic information/functinality of a failed check domicile monitor diff error"
    }