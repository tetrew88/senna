"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientTagsErrors.failedUpdateNetworkClientTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkClientTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkClientTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkClientTags
    target = NetworkClientTarget()
    mothers = (NetworkClientTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "networkClientTagsError",
        "event": "failed update network client tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network client tags error",
        "classDescription": "class contained all basic information/functinality of a failed update network client tags error"
    }
