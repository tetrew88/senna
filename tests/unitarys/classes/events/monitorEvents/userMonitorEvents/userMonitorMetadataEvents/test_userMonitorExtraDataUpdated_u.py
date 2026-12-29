"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorMetadataEvents.userMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorExtraDataUpdated
    target = UserMonitorTarget()
    mothers = (MonitorExtraDataUpdated, UserMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "userMonitorMetadataEvent",
        "event": "user monitor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor extra data updated event",
        "classDescription": "class contained all basic information/functinality of a user monitor extra data updated event"
    }
