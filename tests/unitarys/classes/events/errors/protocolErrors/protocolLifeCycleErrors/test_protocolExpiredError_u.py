"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.protocolExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolExpiredError
    target = ProtocolTarget()
    mothers = (ProtocolLifeCycleError,)
    defaultValues = {
        "eventType": "protocolLifeCycleError",
        "event": "protocol expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of protocol expired error",
        "classDescription": "class contained all basic information/functinality of a protocol expired error"
    }