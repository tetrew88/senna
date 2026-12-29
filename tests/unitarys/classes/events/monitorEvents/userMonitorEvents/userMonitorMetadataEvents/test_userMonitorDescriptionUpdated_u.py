"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorMetadataEvents.userMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorDescriptionUpdated
    target = UserMonitorTarget()
    mothers = (MonitorDescriptionUpdated, UserMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "userMonitorMetadataEvent",
        "event": "user monitor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor description updated event",
        "classDescription": "class contained all basic information/functinality of a user monitor description updated event"
    }
