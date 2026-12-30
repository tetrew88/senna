"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorTagsErrors.failedUpdateProgrammedTaskMonitorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskMonitorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskMonitorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskMonitorTags
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedUpdateMonitorTags, ProgrammedTaskMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "programmedTaskMonitorTagsError",
        "event": "failed update programmed task monitor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task monitor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task monitor tags error"
    }
