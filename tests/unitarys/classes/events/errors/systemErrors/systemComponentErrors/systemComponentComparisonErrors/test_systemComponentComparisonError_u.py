"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.systemComponentComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_systemComponentComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = SystemComponentComparisonError
    target = SystemComponentTarget()
    mothers = (ClassComparisonError, SystemComponentError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemComponentComparisonError",
        "event": "system component comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system component comparison error",
        "classDescription": "class contained all basic information/functinality of all system component comparison error of the core"
    }
