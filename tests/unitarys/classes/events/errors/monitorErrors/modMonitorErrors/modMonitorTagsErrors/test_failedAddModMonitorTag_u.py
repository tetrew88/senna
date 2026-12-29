"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorTagsErrors.failedAddModMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddModMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddModMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddModMonitorTag
    target = ModMonitorTarget()
    mothers = (FailedAddMonitorTag, ModMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "modMonitorTagsError",
        "event": "failed add mod monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add mod monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add mod monitor tag error"
    }
