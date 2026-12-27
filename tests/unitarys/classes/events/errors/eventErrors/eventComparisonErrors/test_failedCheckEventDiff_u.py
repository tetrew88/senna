"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventComparisonErrors.failedCheckEventDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckEventDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEventDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckEventDiff
    target = EventTarget()
    mothers = (EventComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "eventComparisonError",
        "event": "failed check event diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check event diff error",
        "classDescription": "class contained all basic information/functinality of a failed check event diff error"
    }
