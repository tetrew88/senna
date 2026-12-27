"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventComparisonErrors.failedCheckEventEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckEventEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEventEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckEventEquality
    target = EventTarget()
    mothers = (EventComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "eventComparisonError",
        "event": "failed check event equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check event equality error",
        "classDescription": "class contained all basic information/functinality of a failed check event equality error"
    }
