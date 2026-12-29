"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorOperationEvents.userMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorOperationEvent
    target = UserMonitorTarget()
    mothers = (MonitorOperationEvent, UserMonitorEvent)
    defaultValues = {
        "monitorAction": "",
        "eventType": "userMonitorOperationEvent",
        "event": "user monitor operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor operation event",
        "classDescription": "class contained all basic information/functinality of a user monitor operation event"
    }
