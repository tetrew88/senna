"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolError
    target = ProtocolTarget()
    mothers = (ProtocolEvent, ClassError)
    defaultValues = {
        "eventType": "protocolError",
        "event": "protocol error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol error",
        "classDescription": "class contained all basic information/functinality of all protocol error of the core"
    }