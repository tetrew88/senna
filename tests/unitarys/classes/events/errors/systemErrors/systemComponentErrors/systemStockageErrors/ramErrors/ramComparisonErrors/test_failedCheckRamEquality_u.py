"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.failedCheckRamEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckRamEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckRamEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckRamEquality
    target = RamTarget()
    mothers = (FailedCheckSystemStockageEquality, RamComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "ramComparisonError",
        "event": "failed check ram equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check ram equality error",
        "classDescription": "class contained all basic information/functinality of a failed check ram equality error"
    }
