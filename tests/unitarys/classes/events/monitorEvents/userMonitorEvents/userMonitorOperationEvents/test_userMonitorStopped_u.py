"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorOperationEvents.userMonitorStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorStopped
    target = UserMonitorTarget()
    mothers = (MonitorStopped, UserMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "userMonitorOperationEvent",
        "event": "user monitor stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor stopped event",
        "classDescription": "class contained all basic information/functinality of a user monitor stopped event"
    }
