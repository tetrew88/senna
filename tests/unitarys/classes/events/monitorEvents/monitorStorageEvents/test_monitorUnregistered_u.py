"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStorageEvents.monitorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorUnregistered
    target = MonitorTarget()
    mothers = (MonitorStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "monitorStorageEvent",
        "event": "monitor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor unregistered event",
        "classDescription": "class contained all basic information/functinality of a monitor unregistered event"
    }
