"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorLifeCycleEvents.monitorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_monitorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the MonitorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = MonitorCloned
    target = MonitorTarget()
    mothers = (MonitorLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "monitorLifeCycleEvent",
        "event": "monitor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor cloned event",
        "classDescription": "class contained all basic information/functinality of a monitor cloned event"
    }
