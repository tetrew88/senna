"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorTagsErrors.failedRemoveProcessMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveProcessMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveProcessMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveProcessMonitorTag
    target = ProcessMonitorTarget()
    mothers = (FailedRemoveMonitorTag, ProcessMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "processMonitorTagsError",
        "event": "failed remove process monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove process monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove process monitor tag error"
    }
