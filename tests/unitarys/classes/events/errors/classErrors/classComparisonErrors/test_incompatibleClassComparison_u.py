"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.incompatibleClassComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleClassComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleClassComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleClassComparison
    target = MainClassTarget()
    mothers = (ClassComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "classComparisonError",
        "event": "incompatible class comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible class comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible class comparison error"
    }
