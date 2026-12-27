"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerTagsErrors.failedRemoveNetworkServerTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveNetworkServerTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveNetworkServerTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveNetworkServerTag
    target = NetworkServerTarget()
    mothers = (NetworkServerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "networkServerTagsError",
        "event": "failed remove network server tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove network server tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove network server tag error"
    }
