"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageComparisonErrors.failedCheckMessageDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckMessageDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMessageDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckMessageDiff
    target = MessageTarget()
    mothers = (MessageComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "messageComparisonError",
        "event": "failed check message diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check message diff error",
        "classDescription": "class contained all basic information/functinality of a failed check message diff error"
    }
