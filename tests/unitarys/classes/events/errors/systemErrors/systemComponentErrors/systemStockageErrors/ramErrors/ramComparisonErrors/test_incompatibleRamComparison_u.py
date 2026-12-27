"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramComparisonErrors.incompatibleRamComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleRamComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleRamComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleRamComparison
    target = RamTarget()
    mothers = (IncompatibleSystemStockageComparison, RamComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "ramComparisonError",
        "event": "incompatible ram comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible ram comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible ram comparison error"
    }
