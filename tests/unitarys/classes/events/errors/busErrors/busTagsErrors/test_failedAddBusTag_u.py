"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busTagsErrors.failedAddBusTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddBusTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddBusTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddBusTag
    target = BusTarget()
    mothers = (BusTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "busTagsError",
        "event": "failed add bus tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add bus tag error",
        "classDescription": "class contained all basic information/functinality of a failed add bus tag error"
    }
