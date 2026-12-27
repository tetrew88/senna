"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.monitorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorLifeCycleError
    target = MonitorTarget()
    mothers = (ClassLifeCycleError, MonitorError)
    defaultValues = {
        "eventType": "monitorLifeCycleError",
        "event": "monitor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of monitor life cycle error",
        "classDescription": "class contained all basic information/functinality of all monitor life cycle error of the core"
    }
