"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busComparisonErrors.busComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_busComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the BusComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = BusComparisonError
    target = BusTarget()
    mothers = (ClassComparisonError, BusError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "busComparisonError",
        "event": "bus comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bus comparison error",
        "classDescription": "class contained all basic information/functinality of all bus comparison error of the core"
    }
