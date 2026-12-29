"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStorageEvents.userMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorStorageEvent
    target = UserMonitorTarget()
    mothers = (MonitorStorageEvent, UserMonitorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "userMonitorStorageEvent",
        "event": "user monitor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor storage event",
        "classDescription": "class contained all basic information/functinality of a user monitor storage event"
    }
