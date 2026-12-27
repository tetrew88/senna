"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorTagsErrors.failedUpdateProcessMonitorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessMonitorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessMonitorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessMonitorTags
    target = ProcessMonitorTarget()
    mothers = (FailedUpdateMonitorTags, ProcessMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "processMonitorTagsError",
        "event": "failed update process monitor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update process monitor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update process monitor tags error"
    }
