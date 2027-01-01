"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busComparisonErrors.failedCheckBusDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckBusDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBusDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckBusDiff
    target = BusTarget()
    mothers = (BusComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "busComparisonError",
        "event": "failed check bus diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bus diff error",
        "classDescription": "class contained all basic information/functinality of a failed check bus diff error"
    }
