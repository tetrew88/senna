"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAccessErrors.userMonitorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorAccessError
    target = UserMonitorTarget()
    mothers = (MonitorAccessError, UserMonitorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "userMonitorAccessError",
        "event": "user monitor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of user monitor access error",
        "classDescription": "class contained all basic information/functinality of a user monitor access error"
    }
