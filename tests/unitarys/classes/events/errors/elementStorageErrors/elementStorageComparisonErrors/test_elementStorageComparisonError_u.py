"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageComparisonErrors.elementStorageComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_elementStorageComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ElementStorageComparisonError
    target = ElementStorageTarget()
    mothers = (ClassComparisonError, ElementStorageError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "elementStorageComparisonError",
        "event": "element storage comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of element storage comparison error",
        "classDescription": "class contained all basic information/functinality of all element storage comparison error of the core"
    }