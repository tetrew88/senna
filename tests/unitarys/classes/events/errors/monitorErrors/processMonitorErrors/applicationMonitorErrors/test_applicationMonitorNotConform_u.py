"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorNotConform
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorNotConform, ApplicationMonitorError)
    defaultValues = {
        "eventType": "applicationMonitorError",
        "event": "application monitor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of application monitor not conform error",
        "classDescription": "class contained all basic information/functinality of an application monitor not conform error"
    }
