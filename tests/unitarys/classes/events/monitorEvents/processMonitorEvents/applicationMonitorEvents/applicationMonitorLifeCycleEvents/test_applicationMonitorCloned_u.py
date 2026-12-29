"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_applicationMonitorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ApplicationMonitorCloned
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorCloned, ApplicationMonitorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "applicationMonitorLifeCycleEvent",
        "event": "application monitor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor cloned event",
        "classDescription": "class contained all basic information/functinality of an application monitor cloned event"
    }
