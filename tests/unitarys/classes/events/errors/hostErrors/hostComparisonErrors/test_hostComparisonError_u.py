"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostComparisonErrors.hostComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_hostComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the HostComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = HostComparisonError
    target = HostTarget()
    mothers = (ClassComparisonError, HostError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "hostComparisonError",
        "event": "host comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of host comparison error",
        "classDescription": "class contained all basic information/functinality of all host comparison error of the core"
    }
