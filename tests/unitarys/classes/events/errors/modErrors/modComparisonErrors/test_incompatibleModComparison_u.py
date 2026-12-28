"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modComparisonErrors.incompatibleModComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleModComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleModComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleModComparison
    target = ModTarget()
    mothers = (ModComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "modComparisonError",
        "event": "incompatible mod comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible mod comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible mod comparison error"
    }
