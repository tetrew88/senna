"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorTagsEvents.applicationMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorTagRemoved
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorTagRemoved, ApplicationMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "applicationMonitorTagsEvent",
        "event": "application monitor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor tag removed event",
        "classDescription": "class contained all basic information/functinality of an application monitor tag removed event"
    }
