"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerMetadataErrors.failedUpdateNetworkServerDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkServerDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkServerDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkServerDescription
    target = NetworkServerTarget()
    mothers = (NetworkServerMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "networkServerMetadataError",
        "event": "failed update network server description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network server description error",
        "classDescription": "class contained all basic information/functinality of a failed update network server description error"
    }
