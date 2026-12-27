"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerMetadataErrors.failedUpdateNetworkServerExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkServerExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkServerExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkServerExtraData
    target = NetworkServerTarget()
    mothers = (NetworkServerMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "networkServerMetadataError",
        "event": "failed update network server extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network server extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update network server extra data error"
    }
