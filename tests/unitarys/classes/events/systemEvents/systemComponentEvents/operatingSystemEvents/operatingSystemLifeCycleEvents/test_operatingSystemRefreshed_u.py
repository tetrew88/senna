"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemRefreshed import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemRefreshed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemRefreshed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemRefreshed
    target = OperatingSystemTarget()
    mothers = (SystemComponentRefreshed, OperatingSystemLifeCycleEvent)
    defaultValues = {
        "eventType": "operatingSystemLifeCycleEvent",
        "event": "operating system refreshed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system refreshed event",
        "classDescription": "class contained all basic information/functinality of an operating system refreshed event"
    }
