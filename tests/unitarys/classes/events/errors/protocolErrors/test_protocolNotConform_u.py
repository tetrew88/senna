"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolNotConform
    target = ProtocolTarget()
    mothers = (ClassNotConform, ProtocolError)
    defaultValues = {
        "eventType": "protocolError",
        "event": "protocol not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of protocol not conform error",
        "classDescription": "class contained all basic information/functinality of a protocol not conform error"
    }