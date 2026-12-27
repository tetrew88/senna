"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostComparisonErrors.failedCheckExternalHostDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckExternalHostDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckExternalHostDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckExternalHostDiff
    target = ExternalHostTarget()
    mothers = (FailedCheckHostDiff, ExternalHostComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "externalHostComparisonError",
        "event": "failed check external host diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check external host diff error",
        "classDescription": "class contained all basic information/functinality of a failed check external host diff error"
    }
