"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.failedCheckRamDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckRamDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckRamDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckRamDiff
    target = RamTarget()
    mothers = (FailedCheckSystemStockageDiff, RamComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "ramComparisonError",
        "event": "failed check ram diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check ram diff error",
        "classDescription": "class contained all basic information/functinality of a failed check ram diff error"
    }
