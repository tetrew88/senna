"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedCreateProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateProtocol
    target = ProtocolTarget()
    mothers = (ProtocolLifeCycleError,)
    defaultValues = {
        "eventType": "protocolLifeCycleError",
        "event": "failed create protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create protocol error",
        "classDescription": "class contained all basic information/functinality of a failed create protocol error"
    }