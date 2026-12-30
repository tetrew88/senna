"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorTagsErrors.programmedTaskMonitorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorTagsError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorTagsError, ProgrammedTaskMonitorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "programmedTaskMonitorTagsError",
        "event": "programmed task monitor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task monitor tags error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor tags error"
    }
