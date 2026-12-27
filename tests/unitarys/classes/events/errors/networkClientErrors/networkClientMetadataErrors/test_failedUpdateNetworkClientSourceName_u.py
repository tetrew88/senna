"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientMetadataErrors.failedUpdateNetworkClientSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkClientSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkClientSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkClientSourceName
    target = NetworkClientTarget()
    mothers = (NetworkClientMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "networkClientMetadataError",
        "event": "failed update network client source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network client source name error",
        "classDescription": "class contained all basic information/functinality of a failed update network client source name error"
    }
