"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorTagsErrors.failedAddMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddMonitorTag
    target = MonitorTarget()
    mothers = (MonitorTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "monitorTagsError",
        "event": "failed add monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add monitor tag error"
    }
