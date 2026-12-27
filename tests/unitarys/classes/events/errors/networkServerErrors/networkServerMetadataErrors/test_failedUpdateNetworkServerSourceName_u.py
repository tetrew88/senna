"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerMetadataErrors.failedUpdateNetworkServerSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkServerSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkServerSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkServerSourceName
    target = NetworkServerTarget()
    mothers = (NetworkServerMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "networkServerMetadataError",
        "event": "failed update network server source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network server source name error",
        "classDescription": "class contained all basic information/functinality of a failed update network server source name error"
    }
