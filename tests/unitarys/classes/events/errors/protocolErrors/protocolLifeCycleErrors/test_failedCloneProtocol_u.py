"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedCloneProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneProtocol
    target = ProtocolTarget()
    mothers = (ProtocolLifeCycleError,)
    defaultValues = {
        "eventType": "protocolLifeCycleError",
        "event": "failed clone protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone protocol error",
        "classDescription": "class contained all basic information/functinality of a failed clone protocol error"
    }