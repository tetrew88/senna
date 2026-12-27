"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageComparisonErrors.messageComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_messageComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the MessageComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = MessageComparisonError
    target = MessageTarget()
    mothers = (ClassComparisonError, MessageError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "messageComparisonError",
        "event": "message comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of message comparison error",
        "classDescription": "class contained all basic information/functinality of all message comparison error of the core"
    }
