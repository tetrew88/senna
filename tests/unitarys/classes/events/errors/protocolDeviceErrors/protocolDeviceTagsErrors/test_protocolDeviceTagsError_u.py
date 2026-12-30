"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceTagsErrors.protocolDeviceTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceTagsError
    target = ProtocolDeviceTarget()
    mothers = (ClassTagsError, ProtocolDeviceError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "protocolDeviceTagsError",
        "event": "protocol device tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol device tags error",
        "classDescription": "class contained all basic information/functinality of all protocol device tags error of the core"
    }