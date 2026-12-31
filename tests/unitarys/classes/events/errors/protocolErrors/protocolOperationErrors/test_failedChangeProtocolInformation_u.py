"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedChangeProtocolInformation import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProtocolInformation_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProtocolInformation

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProtocolInformation
    target = ProtocolTarget()
    mothers = (ProtocolOperationError,)
    defaultValues = {
        "protocolAction": "changeInformation",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationError",
        "event": "failed change protocol information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change protocol information error",
        "classDescription": "class contained all basic information/functinality of a failed change protocol information error"
    }