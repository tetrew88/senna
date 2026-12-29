"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorNotConform
    target = UserMonitorTarget()
    mothers = (MonitorNotConform, UserMonitorError)
    defaultValues = {
        "eventType": "userMonitorError",
        "event": "user monitor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of user monitor not conform error",
        "classDescription": "class contained all basic information/functinality of a user monitor not conform error"
    }
