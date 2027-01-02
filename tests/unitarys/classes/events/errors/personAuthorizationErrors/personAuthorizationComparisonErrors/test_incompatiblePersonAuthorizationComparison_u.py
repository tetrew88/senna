"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationComparisonErrors.incompatiblePersonAuthorizationComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatiblePersonAuthorizationComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatiblePersonAuthorizationComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatiblePersonAuthorizationComparison
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personAuthorizationComparisonError",
        "event": "incompatible person authorization comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible person authorization comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible person authorization comparison error"
    }
