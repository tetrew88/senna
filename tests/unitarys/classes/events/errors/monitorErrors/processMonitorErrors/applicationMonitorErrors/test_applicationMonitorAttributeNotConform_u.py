"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorAttributeNotConform
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorAttributeNotConform, ApplicationMonitorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "applicationMonitorError",
        "event": "application monitor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of application monitor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of an application monitor attribute not conform error"
    }
