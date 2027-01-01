"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busTagsErrors.failedUpdateBusTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBusTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBusTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBusTags
    target = BusTarget()
    mothers = (BusTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "busTagsError",
        "event": "failed update bus tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bus tags error",
        "classDescription": "class contained all basic information/functinality of a failed update bus tags error"
    }
