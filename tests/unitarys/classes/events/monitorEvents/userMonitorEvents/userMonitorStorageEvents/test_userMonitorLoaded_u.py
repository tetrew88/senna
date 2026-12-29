"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStorageEvents.userMonitorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorLoaded
    target = UserMonitorTarget()
    mothers = (MonitorLoaded, UserMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "userMonitorStorageEvent",
        "event": "user monitor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor loaded event",
        "classDescription": "class contained all basic information/functinality of a user monitor loaded event"
    }
