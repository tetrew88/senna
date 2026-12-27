"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemCloned import *
from tests.commons.commonOperationTests_u import *

class Test_systemCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the SystemCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = SystemCloned
    target = SystemTarget()
    mothers = (SystemLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "systemLifeCycleEvent",
        "event": "system cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system cloned event",
        "classDescription": "class contained all basic information/functinality of a system cloned event"
    }
