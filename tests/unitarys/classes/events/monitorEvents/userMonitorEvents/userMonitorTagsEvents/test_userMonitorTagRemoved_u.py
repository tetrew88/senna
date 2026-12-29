"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorTagsEvents.userMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorTagRemoved
    target = UserMonitorTarget()
    mothers = (MonitorTagRemoved, UserMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "userMonitorTagsEvent",
        "event": "user monitor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor tag removed event",
        "classDescription": "class contained all basic information/functinality of a user monitor tag removed event"
    }
