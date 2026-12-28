"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationComparisonErrors.applicationComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_applicationComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ApplicationComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ApplicationComparisonError
    target = ApplicationTarget()
    mothers = (ClassComparisonError, ApplicationError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "applicationComparisonError",
        "event": "application comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of application comparison error",
        "classDescription": "class contained all basic information/functinality of all application comparison error of the core"
    }
