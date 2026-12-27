"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemCloned import *
from tests.commons.commonOperationTests_u import *

class Test_operatingSystemCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = OperatingSystemCloned
    target = OperatingSystemTarget()
    mothers = (SystemComponentCloned, OperatingSystemLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "operatingSystemLifeCycleEvent",
        "event": "operating system cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system cloned event",
        "classDescription": "class contained all basic information/functinality of an operating system cloned event"
    }
