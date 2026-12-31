"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolReadOnlyError
    target = ProtocolTarget()
    mothers = (ProtocolStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolStateError",
        "event": "protocol read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of protocol read only error",
        "classDescription": "class contained all basic information/functinality of a protocol read only error"
    }