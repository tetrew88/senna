"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.classComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_classComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ClassComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ClassComparisonError
    target = MainClassTarget()
    mothers = (ClassComparisonEvent, ClassError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "classComparisonError",
        "event": "class comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of class comparison error",
        "classDescription": "class contained all basic information/functinality of all class comparison error of the core"
    }
