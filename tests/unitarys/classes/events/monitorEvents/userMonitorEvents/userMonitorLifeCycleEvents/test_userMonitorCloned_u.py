"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_userMonitorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = UserMonitorCloned
    target = UserMonitorTarget()
    mothers = (MonitorCloned, UserMonitorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "userMonitorLifeCycleEvent",
        "event": "user monitor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor cloned event",
        "classDescription": "class contained all basic information/functinality of a user monitor cloned event"
    }
