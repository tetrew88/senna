"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.failedCheckSystemStockageEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckSystemStockageEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystemStockageEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckSystemStockageEquality
    target = SystemStockageTarget()
    mothers = (FailedCheckSystemComponentEquality, FailedCheckFolderEquality, SystemStockageComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemStockageComparisonError",
        "event": "failed check system stockage equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system stockage equality error",
        "classDescription": "class contained all basic information/functinality of a failed check system stockage equality error"
    }
