"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.monitorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorExpiredError
    target = MonitorTarget()
    mothers = (MonitorLifeCycleError,)
    defaultValues = {
        "eventType": "monitorLifeCycleError",
        "event": "monitor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of monitor expired error",
        "classDescription": "class contained all basic information/functinality of a monitor expired error"
    }
