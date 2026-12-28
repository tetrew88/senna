"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessComparisonErrors.incompatibleExternalProcessComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleExternalProcessComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleExternalProcessComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleExternalProcessComparison
    target = ExternalProcessTarget()
    mothers = (IncompatibleProcessComparison, ExternalProcessComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "externalProcessComparisonError",
        "event": "incompatible external process comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible external process comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible external process comparison error"
    }
