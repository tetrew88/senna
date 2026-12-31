"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolAttributeNotConform
    target = ProtocolTarget()
    mothers = (ClassAttributeNotConform, ProtocolError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "protocolError",
        "event": "protocol attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of protocol attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a protocol attribute not conform error"
    }