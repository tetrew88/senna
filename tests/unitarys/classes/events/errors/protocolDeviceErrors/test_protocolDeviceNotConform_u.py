"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceNotConform
    target = ProtocolDeviceTarget()
    mothers = (ClassNotConform, ProtocolDeviceError)
    defaultValues = {
        "eventType": "protocolDeviceError",
        "event": "protocol device not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of protocol device not conform error",
        "classDescription": "class contained all basic information/functinality of a protocol device not conform error"
    }