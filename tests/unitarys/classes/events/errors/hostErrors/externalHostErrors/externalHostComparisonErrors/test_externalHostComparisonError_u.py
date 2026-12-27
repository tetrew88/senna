"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostComparisonErrors.externalHostComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_externalHostComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ExternalHostComparisonError
    target = ExternalHostTarget()
    mothers = (HostComparisonError, ExternalHostError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "externalHostComparisonError",
        "event": "external host comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of external host comparison error",
        "classDescription": "class contained all basic information/functinality of all external host comparison error of the core"
    }
