"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorTagsErrors.failedRemoveProgrammedTaskMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveProgrammedTaskMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveProgrammedTaskMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveProgrammedTaskMonitorTag
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedRemoveMonitorTag, ProgrammedTaskMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "programmedTaskMonitorTagsError",
        "event": "failed remove programmed task monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove programmed task monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove programmed task monitor tag error"
    }
