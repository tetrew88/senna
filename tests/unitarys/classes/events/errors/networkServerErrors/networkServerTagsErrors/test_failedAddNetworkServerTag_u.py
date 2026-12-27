"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerTagsErrors.failedAddNetworkServerTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddNetworkServerTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddNetworkServerTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddNetworkServerTag
    target = NetworkServerTarget()
    mothers = (NetworkServerTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "networkServerTagsError",
        "event": "failed add network server tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add network server tag error",
        "classDescription": "class contained all basic information/functinality of a failed add network server tag error"
    }
