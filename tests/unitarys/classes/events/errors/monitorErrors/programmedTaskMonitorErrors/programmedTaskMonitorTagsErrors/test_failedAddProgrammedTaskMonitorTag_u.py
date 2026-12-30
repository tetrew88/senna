"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorTagsErrors.failedAddProgrammedTaskMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddProgrammedTaskMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddProgrammedTaskMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddProgrammedTaskMonitorTag
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedAddMonitorTag, ProgrammedTaskMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "programmedTaskMonitorTagsError",
        "event": "failed add programmed task monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add programmed task monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add programmed task monitor tag error"
    }
