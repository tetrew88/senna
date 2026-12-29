"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.userMonitorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorOperationError
    target = UserMonitorTarget()
    mothers = (MonitorOperationError, UserMonitorError)
    defaultValues = {
        "monitorAction": "",
        "eventType": "userMonitorOperationError",
        "event": "user monitor operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor operation error",
        "classDescription": "class contained all basic information/functinality of a user monitor operation error"
    }
