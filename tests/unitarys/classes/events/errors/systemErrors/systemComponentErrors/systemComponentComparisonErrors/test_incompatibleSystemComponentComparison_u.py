"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.incompatibleSystemComponentComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleSystemComponentComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleSystemComponentComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleSystemComponentComparison
    target = SystemComponentTarget()
    mothers = (SystemComponentComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemComponentComparisonError",
        "event": "incompatible system component comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible system component comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible system component comparison error"
    }
