"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageComparisonErrors.failedCheckMessageEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckMessageEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMessageEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckMessageEquality
    target = MessageTarget()
    mothers = (MessageComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "messageComparisonError",
        "event": "failed check message equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check message equality error",
        "classDescription": "class contained all basic information/functinality of a failed check message equality error"
    }
