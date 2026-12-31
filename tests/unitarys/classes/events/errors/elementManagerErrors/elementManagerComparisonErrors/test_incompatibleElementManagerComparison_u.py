"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerComparisonErrors.incompatibleElementManagerComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleElementManagerComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleElementManagerComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleElementManagerComparison
    target = ElementManagerTarget()
    mothers = (ElementManagerComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "elementManagerComparisonError",
        "event": "incompatible element manager comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible element manager comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible element manager comparison error"
    }