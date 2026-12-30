"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileComparisonErrors.failedCheckDomicileEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckDomicileEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckDomicileEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckDomicileEquality
    target = DomicileTarget()
    mothers = (DomicileComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "domicileComparisonError",
        "event": "failed check domicile equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check domicile equality error",
        "classDescription": "class contained all basic information/functinality of a failed check domicile equality error"
    }