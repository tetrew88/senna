"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorTagsErrors.applicationMonitorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorTagsError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorTagsError, ApplicationMonitorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "applicationMonitorTagsError",
        "event": "application monitor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of application monitor tags error",
        "classDescription": "class contained all basic information/functinality of an application monitor tags error"
    }
