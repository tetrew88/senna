"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personComparisonErrors.personComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_personComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the PersonComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = PersonComparisonError
    target = PersonTarget()
    mothers = (ClassComparisonError, PersonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "personComparisonError",
        "event": "person comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person comparison error",
        "classDescription": "class contained all basic information/functinality of all person comparison error of the core"
    }
