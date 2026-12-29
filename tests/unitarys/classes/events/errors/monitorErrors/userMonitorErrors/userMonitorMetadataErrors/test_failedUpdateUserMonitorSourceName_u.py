"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorMetadataErrors.failedUpdateUserMonitorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserMonitorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserMonitorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserMonitorSourceName
    target = UserMonitorTarget()
    mothers = (FailedUpdateMonitorSourceName, UserMonitorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "userMonitorMetadataError",
        "event": "failed update user monitor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user monitor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update user monitor source name error"
    }
