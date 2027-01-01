"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_measureMonitorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = MeasureMonitorCloned
    target = MeasureMonitorTarget()
    mothers = (MonitorCloned, MeasureMonitorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "measureMonitorLifeCycleEvent",
        "event": "measure monitor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor cloned event",
        "classDescription": "class contained all basic information/functinality of a measure monitor cloned event"
    }