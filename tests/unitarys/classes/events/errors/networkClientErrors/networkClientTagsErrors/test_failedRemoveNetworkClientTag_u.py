"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientTagsErrors.failedRemoveNetworkClientTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveNetworkClientTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveNetworkClientTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveNetworkClientTag
    target = NetworkClientTarget()
    mothers = (NetworkClientTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "networkClientTagsError",
        "event": "failed remove network client tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove network client tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove network client tag error"
    }
