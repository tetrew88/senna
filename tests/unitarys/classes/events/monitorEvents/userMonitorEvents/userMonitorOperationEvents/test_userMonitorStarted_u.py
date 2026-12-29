"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorOperationEvents.userMonitorStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorStarted
    target = UserMonitorTarget()
    mothers = (MonitorStarted, UserMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "userMonitorOperationEvent",
        "event": "user monitor started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor started event",
        "classDescription": "class contained all basic information/functinality of a user monitor started event"
    }
