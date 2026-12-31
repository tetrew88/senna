"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolPriorityError
    target = ProtocolTarget()
    mothers = (ProtocolStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "protocolStateError",
        "event": "protocol priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of protocol priority error",
        "classDescription": "class contained all basic information/functinality of a protocol priority error"
    }