"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolTagsErrors.protocolTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolTagsError
    target = ProtocolTarget()
    mothers = (ClassTagsError, ProtocolError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "protocolTagsError",
        "event": "protocol tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol tags error",
        "classDescription": "class contained all basic information/functinality of all protocol tags error of the core"
    }