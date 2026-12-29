"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.failedCheckUsers import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckUsers_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckUsers

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckUsers
    target = UserMonitorTarget()
    mothers = (FailedExecuteMonitorCheck, UserMonitorOperationError)
    defaultValues = {
        "monitorAction": "check",
        "eventType": "userMonitorOperationError",
        "event": "failed check users",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check users error",
        "classDescription": "class contained all basic information/functinality of a failed check users error"
    }
