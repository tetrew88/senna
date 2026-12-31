"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedSendProtocolValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSendProtocolValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSendProtocolValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSendProtocolValue
    target = ProtocolTarget()
    mothers = (ProtocolOperationError,)
    defaultValues = {
        "protocolAction": "sendValue",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationError",
        "event": "failed send protocol value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed send protocol value error",
        "classDescription": "class contained all basic information/functinality of a failed send protocol value error"
    }