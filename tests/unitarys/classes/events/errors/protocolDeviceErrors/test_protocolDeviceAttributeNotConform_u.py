"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceAttributeNotConform
    target = ProtocolDeviceTarget()
    mothers = (ClassAttributeNotConform, ProtocolDeviceError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "protocolDeviceError",
        "event": "protocol device attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of protocol device attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a protocol device attribute not conform error"
    }