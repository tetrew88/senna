"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.userMonitorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorExpiredError
    target = UserMonitorTarget()
    mothers = (MonitorExpiredError, UserMonitorLifeCycleError)
    defaultValues = {
        "eventType": "userMonitorLifeCycleError",
        "event": "user monitor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of user monitor expired error",
        "classDescription": "class contained all basic information/functinality of a user monitor expired error"
    }
