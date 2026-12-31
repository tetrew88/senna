"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedInitializeProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeProtocol
    target = ProtocolTarget()
    mothers = (ProtocolLifeCycleError,)
    defaultValues = {
        "eventType": "protocolLifeCycleError",
        "event": "failed initialize protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize protocol error",
        "classDescription": "class contained all basic information/functinality of a failed initialize protocol error"
    }