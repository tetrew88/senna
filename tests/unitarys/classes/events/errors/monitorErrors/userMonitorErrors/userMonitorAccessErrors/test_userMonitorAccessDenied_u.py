"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAccessErrors.userMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorAccessDenied
    target = UserMonitorTarget()
    mothers = (MonitorAccessDenied, UserMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "userMonitorAccessError",
        "event": "user monitor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of user monitor access denied error",
        "classDescription": "class contained all basic information/functinality of a user monitor access denied error"
    }
