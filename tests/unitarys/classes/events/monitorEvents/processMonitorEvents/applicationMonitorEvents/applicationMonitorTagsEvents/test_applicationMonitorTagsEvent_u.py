"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorTagsEvents.applicationMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorTagsEvent
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorTagsEvent, ApplicationMonitorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "applicationMonitorTagsEvent",
        "event": "application monitor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor tags event",
        "classDescription": "class contained all basic information/functinality of an application monitor tags event"
    }
