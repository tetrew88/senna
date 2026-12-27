"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.operatingSystemComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_operatingSystemComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = OperatingSystemComparisonError
    target = OperatingSystemTarget()
    mothers = (SystemComponentComparisonError, OperatingSystemError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "operatingSystemComparisonError",
        "event": "operating system comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of operating system comparison error",
        "classDescription": "class contained all basic information/functinality of an operating system comparison error"
    }
