"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorPriorityError
    target = UserMonitorTarget()
    mothers = (MonitorPriorityError, UserMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "userMonitorStateError",
        "event": "user monitor priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of user monitor priority error",
        "classDescription": "class contained all basic information/functinality of a user monitor priority error"
    }
