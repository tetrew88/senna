"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedStopProtocolSearch import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStopProtocolSearch_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStopProtocolSearch

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStopProtocolSearch
    target = ProtocolTarget()
    mothers = (ProtocolOperationError,)
    defaultValues = {
        "protocolAction": "stopSearch",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationError",
        "event": "failed stop protocol search",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed stop protocol search error",
        "classDescription": "class contained all basic information/functinality of a failed stop protocol search error"
    }