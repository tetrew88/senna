"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessComparisonErrors.externalProcessComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_externalProcessComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ExternalProcessComparisonError
    target = ExternalProcessTarget()
    mothers = (ProcessComparisonError, ExternalProcessError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "externalProcessComparisonError",
        "event": "external process comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of external process comparison error",
        "classDescription": "class contained all basic information/functinality of all external process comparison error of the core"
    }
