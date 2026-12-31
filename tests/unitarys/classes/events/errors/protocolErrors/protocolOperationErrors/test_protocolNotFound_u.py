"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.protocolNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolNotFound
    target = ProtocolTarget()
    mothers = (ProtocolOperationError,)
    defaultValues = {
        "protocolAction": "search",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationError",
        "event": "protocol not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of protocol not found error",
        "classDescription": "class contained all basic information/functinality of a protocol not found error"
    }