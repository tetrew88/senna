"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorMetadataEvents.userMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorIdentityUpdated
    target = UserMonitorTarget()
    mothers = (MonitorIdentityUpdated, UserMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "userMonitorMetadataEvent",
        "event": "user monitor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor identity updated event",
        "classDescription": "class contained all basic information/functinality of a user monitor identity updated event"
    }
