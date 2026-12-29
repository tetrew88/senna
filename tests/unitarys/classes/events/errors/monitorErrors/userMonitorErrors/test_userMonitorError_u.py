"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorError
    target = UserMonitorTarget()
    mothers = (UserMonitorEvent, MonitorError)
    defaultValues = {
        "eventType": "userMonitorError",
        "event": "user monitor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor error",
        "classDescription": "class contained all basic information/functinality of all user monitor error of the core"
    }
