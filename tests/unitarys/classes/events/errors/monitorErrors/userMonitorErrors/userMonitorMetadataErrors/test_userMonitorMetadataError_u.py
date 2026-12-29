"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorMetadataErrors.userMonitorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorMetadataError
    target = UserMonitorTarget()
    mothers = (MonitorMetadataError, UserMonitorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "userMonitorMetadataError",
        "event": "user monitor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user monitor metadata error",
        "classDescription": "class contained all basic information/functinality of a user monitor metadata error"
    }
