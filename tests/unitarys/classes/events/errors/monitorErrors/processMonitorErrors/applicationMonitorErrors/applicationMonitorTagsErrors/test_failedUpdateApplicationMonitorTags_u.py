"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorTagsErrors.failedUpdateApplicationMonitorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateApplicationMonitorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateApplicationMonitorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateApplicationMonitorTags
    target = ApplicationMonitorTarget()
    mothers = (FailedUpdateProcessMonitorTags, ApplicationMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "applicationMonitorTagsError",
        "event": "failed update application monitor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update application monitor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update application monitor tags error"
    }
