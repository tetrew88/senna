"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorError
    target = MonitorTarget()
    mothers = (MonitorEvent, ClassError)
    defaultValues = {
        "eventType": "monitorError",
        "event": "monitor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor error",
        "classDescription": "class contained all basic information/functinality of all monitor error of the core"
    }
