"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorAttributeNotConform
    target = EventMonitorTarget()
    mothers = (MonitorAttributeNotConform, EventMonitorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "eventMonitorError",
        "event": "event monitor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of event monitor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of an event monitor attribute not conform error"
    }
