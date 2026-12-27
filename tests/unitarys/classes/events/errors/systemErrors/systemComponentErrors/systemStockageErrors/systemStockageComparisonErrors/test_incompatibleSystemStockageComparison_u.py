"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.incompatibleSystemStockageComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleSystemStockageComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleSystemStockageComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleSystemStockageComparison
    target = SystemStockageTarget()
    mothers = (IncompatibleSystemComponentComparison, IncompatibleFolderComparison, SystemStockageComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemStockageComparisonError",
        "event": "incompatible system stockage comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible system stockage comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible system stockage comparison error"
    }
