"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorMetadataEvents.applicationMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorMetadataEvent
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorMetadataEvent, ApplicationMonitorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "applicationMonitorMetadataEvent",
        "event": "application monitor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor metadata event",
        "classDescription": "class contained all basic information/functinality of an application monitor metadata event"
    }
