"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAccessErrors.protocolAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolAccessDenied
    target = ProtocolTarget()
    mothers = (ProtocolAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "protocolAccessError",
        "event": "protocol access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of protocol access denied error",
        "classDescription": "class contained all basic information/functinality of a protocol access denied error"
    }