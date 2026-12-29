"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.userMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorLifeCycleError
    target = UserMonitorTarget()
    mothers = (MonitorLifeCycleError, UserMonitorError)
    defaultValues = {
        "eventType": "userMonitorLifeCycleError",
        "event": "user monitor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user monitor life cycle error",
        "classDescription": "class contained all basic information/functinality of a user monitor life cycle error"
    }
