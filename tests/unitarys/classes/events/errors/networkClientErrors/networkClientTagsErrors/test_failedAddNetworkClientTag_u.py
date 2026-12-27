"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientTagsErrors.failedAddNetworkClientTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddNetworkClientTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddNetworkClientTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddNetworkClientTag
    target = NetworkClientTarget()
    mothers = (NetworkClientTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "networkClientTagsError",
        "event": "failed add network client tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add network client tag error",
        "classDescription": "class contained all basic information/functinality of a failed add network client tag error"
    }
