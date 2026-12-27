"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientMetadataErrors.networkClientMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientMetadataError
    target = NetworkClientTarget()
    mothers = (ClassMetadataError, NetworkClientError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "networkClientMetadataError",
        "event": "network client metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network client metadata error",
        "classDescription": "class contained all basic information/functinality of all network client metadata error of the core"
    }
