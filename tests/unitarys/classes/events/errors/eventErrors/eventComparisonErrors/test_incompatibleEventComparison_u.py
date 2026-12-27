"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventComparisonErrors.incompatibleEventComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleEventComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleEventComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleEventComparison
    target = EventTarget()
    mothers = (EventComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "eventComparisonError",
        "event": "incompatible event comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible event comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible event comparison error"
    }
