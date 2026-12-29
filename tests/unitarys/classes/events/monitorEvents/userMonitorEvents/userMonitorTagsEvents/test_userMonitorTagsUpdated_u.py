"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorTagsEvents.userMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorTagsUpdated
    target = UserMonitorTarget()
    mothers = (MonitorTagsUpdated, UserMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "userMonitorTagsEvent",
        "event": "user monitor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor tags updated event",
        "classDescription": "class contained all basic information/functinality of a user monitor tags updated event"
    }
