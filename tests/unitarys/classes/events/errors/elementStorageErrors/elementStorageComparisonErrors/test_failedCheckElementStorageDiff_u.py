"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageComparisonErrors.failedCheckElementStorageDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckElementStorageDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckElementStorageDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckElementStorageDiff
    target = ElementStorageTarget()
    mothers = (ElementStorageComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "elementStorageComparisonError",
        "event": "failed check element storage diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check element storage diff error",
        "classDescription": "class contained all basic information/functinality of a failed check element storage diff error"
    }