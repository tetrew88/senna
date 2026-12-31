"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.protocolConnectionLost import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolConnectionLost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolConnectionLost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolConnectionLost
    target = ProtocolTarget()
    mothers = (ProtocolOperationError,)
    defaultValues = {
        "protocolAction": "loseConnection",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationError",
        "event": "protocol connection lost",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol connection lost error",
        "classDescription": "class contained all basic information/functinality of a protocol connection lost error"
    }