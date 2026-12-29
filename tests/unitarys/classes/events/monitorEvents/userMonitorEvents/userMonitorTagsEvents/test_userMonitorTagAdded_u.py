"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorTagsEvents.userMonitorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorTagAdded
    target = UserMonitorTarget()
    mothers = (MonitorTagAdded, UserMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "userMonitorTagsEvent",
        "event": "user monitor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor tag added event",
        "classDescription": "class contained all basic information/functinality of a user monitor tag added event"
    }
