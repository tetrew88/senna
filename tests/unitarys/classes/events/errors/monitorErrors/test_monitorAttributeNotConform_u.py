"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorAttributeNotConform
    target = MonitorTarget()
    mothers = (ClassAttributeNotConform, MonitorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "monitorError",
        "event": "monitor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of monitor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a monitor attribute not conform error"
    }
