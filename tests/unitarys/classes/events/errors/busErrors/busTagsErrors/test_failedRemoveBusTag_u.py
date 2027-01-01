"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busTagsErrors.failedRemoveBusTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveBusTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveBusTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveBusTag
    target = BusTarget()
    mothers = (BusTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "busTagsError",
        "event": "failed remove bus tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove bus tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove bus tag error"
    }
