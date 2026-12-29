"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorReadOnlyError
    target = UserMonitorTarget()
    mothers = (MonitorReadOnlyError, UserMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "userMonitorStateError",
        "event": "user monitor read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of user monitor read only error",
        "classDescription": "class contained all basic information/functinality of a user monitor read only error"
    }
