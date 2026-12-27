"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerMetadataErrors.networkServerMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerMetadataError
    target = NetworkServerTarget()
    mothers = (ClassMetadataError, NetworkServerError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "networkServerMetadataError",
        "event": "network server metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network server metadata error",
        "classDescription": "class contained all basic information/functinality of all network server metadata error of the core"
    }
