"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostComparisonErrors.failedCheckHostEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckHostEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHostEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckHostEquality
    target = HostTarget()
    mothers = (HostComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "hostComparisonError",
        "event": "failed check host equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check host equality error",
        "classDescription": "class contained all basic information/functinality of a failed check host equality error"
    }
