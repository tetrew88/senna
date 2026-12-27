"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostComparisonErrors.incompatibleExternalHostComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleExternalHostComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleExternalHostComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleExternalHostComparison
    target = ExternalHostTarget()
    mothers = (IncompatibleHostComparison, ExternalHostComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "externalHostComparisonError",
        "event": "incompatible external host comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible external host comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible external host comparison error"
    }
