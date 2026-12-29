"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorMetadataEvents.userMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorSourceNameUpdated
    target = UserMonitorTarget()
    mothers = (MonitorSourceNameUpdated, UserMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "userMonitorMetadataEvent",
        "event": "user monitor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor source name updated event",
        "classDescription": "class contained all basic information/functinality of a user monitor source name updated event"
    }
