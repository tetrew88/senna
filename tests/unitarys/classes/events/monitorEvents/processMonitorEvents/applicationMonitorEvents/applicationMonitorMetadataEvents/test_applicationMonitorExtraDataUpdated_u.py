"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorMetadataEvents.applicationMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorExtraDataUpdated
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorExtraDataUpdated, ApplicationMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "applicationMonitorMetadataEvent",
        "event": "application monitor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application monitor extra data updated event",
        "classDescription": "class contained all basic information/functinality of an application monitor extra data updated event"
    }
