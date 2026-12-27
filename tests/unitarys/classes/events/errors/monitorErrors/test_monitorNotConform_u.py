"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorNotConform
    target = MonitorTarget()
    mothers = (ClassNotConform, MonitorError)
    defaultValues = {
        "eventType": "monitorError",
        "event": "monitor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of monitor not conform error",
        "classDescription": "class contained all basic information/functinality of a monitor not conform error"
    }
