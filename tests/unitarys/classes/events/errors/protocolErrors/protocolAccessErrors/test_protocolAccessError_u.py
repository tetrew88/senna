"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAccessErrors.protocolAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolAccessError
    target = ProtocolTarget()
    mothers = (ClassAccessError, ProtocolError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "protocolAccessError",
        "event": "protocol access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of protocol access error",
        "classDescription": "class contained all basic information/functinality of all protocol access error of the core"
    }