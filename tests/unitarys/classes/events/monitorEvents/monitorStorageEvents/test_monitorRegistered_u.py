"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStorageEvents.monitorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorRegistered
    target = MonitorTarget()
    mothers = (MonitorStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "monitorStorageEvent",
        "event": "monitor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor registered event",
        "classDescription": "class contained all basic information/functinality of a monitor registered event"
    }
