"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.incompatibleSystemComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleSystemComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleSystemComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleSystemComparison
    target = SystemTarget()
    mothers = (SystemComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemComparisonError",
        "event": "incompatible system comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible system comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible system comparison error"
    }
