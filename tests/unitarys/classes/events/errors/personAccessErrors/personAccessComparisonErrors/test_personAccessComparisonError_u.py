"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessComparisonErrors.personAccessComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_personAccessComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = PersonAccessComparisonError
    target = PersonAccessTarget()
    mothers = (ClassComparisonError, PersonAccessError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personAccessComparisonError",
        "event": "person access comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person access comparison error",
        "classDescription": "class contained all basic information/functinality of all person access comparison error of the core"
    }
