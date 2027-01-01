"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busComparisonErrors.failedCheckBusEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckBusEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBusEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckBusEquality
    target = BusTarget()
    mothers = (BusComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "busComparisonError",
        "event": "failed check bus equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bus equality error",
        "classDescription": "class contained all basic information/functinality of a failed check bus equality error"
    }
