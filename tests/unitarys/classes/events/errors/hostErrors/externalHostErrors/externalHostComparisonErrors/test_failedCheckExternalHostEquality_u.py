"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostComparisonErrors.failedCheckExternalHostEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckExternalHostEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckExternalHostEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckExternalHostEquality
    target = ExternalHostTarget()
    mothers = (FailedCheckHostEquality, ExternalHostComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "externalHostComparisonError",
        "event": "failed check external host equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check external host equality error",
        "classDescription": "class contained all basic information/functinality of a failed check external host equality error"
    }
