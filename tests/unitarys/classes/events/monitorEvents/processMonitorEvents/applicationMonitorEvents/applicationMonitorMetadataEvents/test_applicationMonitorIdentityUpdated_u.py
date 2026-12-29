"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorMetadataEvents.applicationMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorIdentityUpdated
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorIdentityUpdated, ApplicationMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "applicationMonitorMetadataEvent",
        "event": "application monitor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor identity updated event",
        "classDescription": "class contained all basic information/functinality of an application monitor identity updated event"
    }
