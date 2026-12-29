"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStorageEvents.userMonitorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorUnregistered
    target = UserMonitorTarget()
    mothers = (MonitorUnregistered, UserMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "userMonitorStorageEvent",
        "event": "user monitor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor unregistered event",
        "classDescription": "class contained all basic information/functinality of a user monitor unregistered event"
    }
