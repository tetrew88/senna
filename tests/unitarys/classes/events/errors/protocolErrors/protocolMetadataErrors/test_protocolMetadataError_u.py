"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolMetadataErrors.protocolMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMetadataError
    target = ProtocolTarget()
    mothers = (ClassMetadataError, ProtocolError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "protocolMetadataError",
        "event": "protocol metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol metadata error",
        "classDescription": "class contained all basic information/functinality of all protocol metadata error of the core"
    }