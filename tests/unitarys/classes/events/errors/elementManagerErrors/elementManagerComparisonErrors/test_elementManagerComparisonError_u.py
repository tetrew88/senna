"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerComparisonErrors.elementManagerComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_elementManagerComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ElementManagerComparisonError
    target = ElementManagerTarget()
    mothers = (ClassComparisonError, ElementManagerError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "elementManagerComparisonError",
        "event": "element manager comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of element manager comparison error",
        "classDescription": "class contained all basic information/functinality of all element manager comparison error of the core"
    }