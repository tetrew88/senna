"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientMetadataErrors.failedUpdateNetworkClientExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkClientExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkClientExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkClientExtraData
    target = NetworkClientTarget()
    mothers = (NetworkClientMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "networkClientMetadataError",
        "event": "failed update network client extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network client extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update network client extra data error"
    }
