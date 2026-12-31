"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedUpdateProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocol
    target = ProtocolTarget()
    mothers = (ProtocolLifeCycleError,)
    defaultValues = {
        "eventType": "protocolLifeCycleError",
        "event": "failed update protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol error"
    }