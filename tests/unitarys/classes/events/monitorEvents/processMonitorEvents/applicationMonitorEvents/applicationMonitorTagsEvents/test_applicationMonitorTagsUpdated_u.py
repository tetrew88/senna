"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorTagsEvents.applicationMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorTagsUpdated
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorTagsUpdated, ApplicationMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "applicationMonitorTagsEvent",
        "event": "application monitor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor tags updated event",
        "classDescription": "class contained all basic information/functinality of an application monitor tags updated event"
    }
