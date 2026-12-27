"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientMetadataErrors.failedUpdateNetworkClientIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkClientIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkClientIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkClientIdentity
    target = NetworkClientTarget()
    mothers = (NetworkClientMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "networkClientMetadataError",
        "event": "failed update network client identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network client identity error",
        "classDescription": "class contained all basic information/functinality of a failed update network client identity error"
    }
