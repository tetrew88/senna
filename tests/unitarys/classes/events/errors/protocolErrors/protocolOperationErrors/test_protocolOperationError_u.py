"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.protocolOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolOperationError
    target = ProtocolTarget()
    mothers = (ProtocolOperationEvent, ProtocolError)
    defaultValues = {
        "protocolAction": "",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationError",
        "event": "protocol operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol operation error",
        "classDescription": "class contained all basic information/functinality of all protocol operation error of the core"
    }