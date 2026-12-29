"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorTagsEvents.applicationMonitorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorTagAdded
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorTagAdded, ApplicationMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "applicationMonitorTagsEvent",
        "event": "application monitor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor tag added event",
        "classDescription": "class contained all basic information/functinality of an application monitor tag added event"
    }
