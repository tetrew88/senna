"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerTagsErrors.failedUpdateNetworkServerTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkServerTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkServerTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkServerTags
    target = NetworkServerTarget()
    mothers = (NetworkServerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "networkServerTagsError",
        "event": "failed update network server tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network server tags error",
        "classDescription": "class contained all basic information/functinality of a failed update network server tags error"
    }
