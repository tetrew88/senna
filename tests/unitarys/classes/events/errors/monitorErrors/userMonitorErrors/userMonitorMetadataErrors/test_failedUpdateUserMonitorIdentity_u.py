"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorMetadataErrors.failedUpdateUserMonitorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserMonitorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserMonitorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserMonitorIdentity
    target = UserMonitorTarget()
    mothers = (FailedUpdateMonitorIdentity, UserMonitorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "userMonitorMetadataError",
        "event": "failed update user monitor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user monitor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update user monitor identity error"
    }
