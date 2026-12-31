"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.protocolLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolLifeCycleError
    target = ProtocolTarget()
    mothers = (ClassLifeCycleError, ProtocolError)
    defaultValues = {
        "eventType": "protocolLifeCycleError",
        "event": "protocol life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol life cycle error",
        "classDescription": "class contained all basic information/functinality of all protocol life cycle error of the core"
    }