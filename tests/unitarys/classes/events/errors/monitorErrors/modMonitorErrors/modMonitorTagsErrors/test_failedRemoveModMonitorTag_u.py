"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorTagsErrors.failedRemoveModMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveModMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveModMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveModMonitorTag
    target = ModMonitorTarget()
    mothers = (FailedRemoveMonitorTag, ModMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "modMonitorTagsError",
        "event": "failed remove mod monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove mod monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove mod monitor tag error"
    }
