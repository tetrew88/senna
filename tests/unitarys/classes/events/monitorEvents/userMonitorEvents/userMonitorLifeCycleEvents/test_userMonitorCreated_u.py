"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorCreated
    target = UserMonitorTarget()
    mothers = (MonitorCreated, UserMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "userMonitorLifeCycleEvent",
        "event": "user monitor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor created event",
        "classDescription": "class contained all basic information/functinality of a user monitor created event"
    }
