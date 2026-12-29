"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorMetadataEvents.applicationMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorSourceNameUpdated
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorSourceNameUpdated, ApplicationMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "applicationMonitorMetadataEvent",
        "event": "application monitor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor source name updated event",
        "classDescription": "class contained all basic information/functinality of an application monitor source name updated event"
    }
