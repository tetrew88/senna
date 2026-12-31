"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedStartProtocolSearch import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartProtocolSearch_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartProtocolSearch

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartProtocolSearch
    target = ProtocolTarget()
    mothers = (ProtocolOperationError,)
    defaultValues = {
        "protocolAction": "startSearch",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationError",
        "event": "failed start protocol search",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start protocol search error",
        "classDescription": "class contained all basic information/functinality of a failed start protocol search error"
    }