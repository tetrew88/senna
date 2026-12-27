"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientMetadataErrors.failedUpdateNetworkClientDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkClientDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkClientDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkClientDescription
    target = NetworkClientTarget()
    mothers = (NetworkClientMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "networkClientMetadataError",
        "event": "failed update network client description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network client description error",
        "classDescription": "class contained all basic information/functinality of a failed update network client description error"
    }
