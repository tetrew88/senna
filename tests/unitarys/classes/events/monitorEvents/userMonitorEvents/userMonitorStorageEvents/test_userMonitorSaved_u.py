"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStorageEvents.userMonitorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorSaved
    target = UserMonitorTarget()
    mothers = (MonitorSaved, UserMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "userMonitorStorageEvent",
        "event": "user monitor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor saved event",
        "classDescription": "class contained all basic information/functinality of a user monitor saved event"
    }
