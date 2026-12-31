"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAccessErrors.failedInspectProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectProtocol
    target = ProtocolTarget()
    mothers = (ProtocolAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "protocolAccessError",
        "event": "failed inspect protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect protocol error",
        "classDescription": "class contained all basic information/functinality of a failed inspect protocol error"
    }