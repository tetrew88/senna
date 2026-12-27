"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.failedCheckSystemStockageDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckSystemStockageDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystemStockageDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckSystemStockageDiff
    target = SystemStockageTarget()
    mothers = (FailedCheckSystemComponentDiff, FailedCheckFolderDiff, SystemStockageComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemStockageComparisonError",
        "event": "failed check system stockage diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system stockage diff error",
        "classDescription": "class contained all basic information/functinality of a failed check system stockage diff error"
    }
