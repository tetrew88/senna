"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessComparisonErrors.incompatiblePersonAccessComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatiblePersonAccessComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatiblePersonAccessComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatiblePersonAccessComparison
    target = PersonAccessTarget()
    mothers = (PersonAccessComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personAccessComparisonError",
        "event": "incompatible person access comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible person access comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible person access comparison error"
    }
