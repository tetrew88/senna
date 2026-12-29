"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorMetadataErrors.failedUpdateUserMonitorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserMonitorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserMonitorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserMonitorExtraData
    target = UserMonitorTarget()
    mothers = (FailedUpdateMonitorExtraData, UserMonitorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "userMonitorMetadataError",
        "event": "failed update user monitor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user monitor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update user monitor extra data error"
    }
