"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStorageEvents.userMonitorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorRegistered
    target = UserMonitorTarget()
    mothers = (MonitorRegistered, UserMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "userMonitorStorageEvent",
        "event": "user monitor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor registered event",
        "classDescription": "class contained all basic information/functinality of a user monitor registered event"
    }
