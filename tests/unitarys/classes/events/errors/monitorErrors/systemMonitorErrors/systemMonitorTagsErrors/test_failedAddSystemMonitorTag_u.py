"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorTagsErrors.failedAddSystemMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddSystemMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddSystemMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddSystemMonitorTag
    target = SystemMonitorTarget()
    mothers = (FailedAddMonitorTag, SystemMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "systemMonitorTagsError",
        "event": "failed add system monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add system monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add system monitor tag error"
    }
