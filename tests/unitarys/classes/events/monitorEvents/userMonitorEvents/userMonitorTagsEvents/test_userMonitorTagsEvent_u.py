"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorTagsEvents.userMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorTagsEvent
    target = UserMonitorTarget()
    mothers = (MonitorTagsEvent, UserMonitorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "userMonitorTagsEvent",
        "event": "user monitor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor tags event",
        "classDescription": "class contained all basic information/functinality of a user monitor tags event"
    }
