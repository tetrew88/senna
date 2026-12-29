"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorNotConform
    target = EventMonitorTarget()
    mothers = (MonitorNotConform, EventMonitorError)
    defaultValues = {
        "eventType": "eventMonitorError",
        "event": "event monitor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of event monitor not conform error",
        "classDescription": "class contained all basic information/functinality of an event monitor not conform error"
    }
