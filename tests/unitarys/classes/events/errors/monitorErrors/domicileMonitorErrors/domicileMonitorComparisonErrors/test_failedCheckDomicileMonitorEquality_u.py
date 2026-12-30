"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorComparisonErrors.failedCheckDomicileMonitorEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckDomicileMonitorEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckDomicileMonitorEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckDomicileMonitorEquality
    target = DomicileMonitorTarget()
    mothers = (FailedCheckMonitorEquality, DomicileMonitorComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "domicileMonitorComparisonError",
        "event": "failed check domicile monitor equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check domicile monitor equality error",
        "classDescription": "class contained all basic information/functinality of a failed check domicile monitor equality error"
    }