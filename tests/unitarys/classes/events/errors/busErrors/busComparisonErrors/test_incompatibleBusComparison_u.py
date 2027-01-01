"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busComparisonErrors.incompatibleBusComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleBusComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleBusComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleBusComparison
    target = BusTarget()
    mothers = (BusComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "busComparisonError",
        "event": "incompatible bus comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible bus comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible bus comparison error"
    }
