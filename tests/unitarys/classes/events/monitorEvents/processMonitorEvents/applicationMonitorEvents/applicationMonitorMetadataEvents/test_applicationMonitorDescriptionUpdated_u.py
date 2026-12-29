"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorMetadataEvents.applicationMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorDescriptionUpdated
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorDescriptionUpdated, ApplicationMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "applicationMonitorMetadataEvent",
        "event": "application monitor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor description updated event",
        "classDescription": "class contained all basic information/functinality of an application monitor description updated event"
    }
