"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorActiveError
    target = UserMonitorTarget()
    mothers = (MonitorActiveError, UserMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "userMonitorStateError",
        "event": "user monitor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of user monitor active error",
        "classDescription": "class contained all basic information/functinality of a user monitor active error"
    }
