"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.protocolAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolAlreadyExists
    target = ProtocolTarget()
    mothers = (ProtocolOperationError,)
    defaultValues = {
        "protocolAction": "add",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationError",
        "event": "protocol already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of protocol already exists error",
        "classDescription": "class contained all basic information/functinality of a protocol already exists error"
    }