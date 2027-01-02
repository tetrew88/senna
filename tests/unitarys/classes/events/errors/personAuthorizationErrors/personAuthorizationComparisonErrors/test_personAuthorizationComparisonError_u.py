"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationComparisonErrors.personAuthorizationComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_personAuthorizationComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = PersonAuthorizationComparisonError
    target = PersonAuthorizationTarget()
    mothers = (ClassComparisonError, PersonAuthorizationError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personAuthorizationComparisonError",
        "event": "person authorization comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person authorization comparison error",
        "classDescription": "class contained all basic information/functinality of all person authorization comparison error of the core"
    }
