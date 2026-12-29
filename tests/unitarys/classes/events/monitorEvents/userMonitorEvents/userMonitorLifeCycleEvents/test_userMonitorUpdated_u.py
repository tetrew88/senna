"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorUpdated
    target = UserMonitorTarget()
    mothers = (MonitorUpdated, UserMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "userMonitorLifeCycleEvent",
        "event": "user monitor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor updated event",
        "classDescription": "class contained all basic information/functinality of a user monitor updated event"
    }
