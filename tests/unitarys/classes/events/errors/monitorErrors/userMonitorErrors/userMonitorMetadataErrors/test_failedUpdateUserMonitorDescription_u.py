"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorMetadataErrors.failedUpdateUserMonitorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserMonitorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserMonitorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserMonitorDescription
    target = UserMonitorTarget()
    mothers = (FailedUpdateMonitorDescription, UserMonitorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "userMonitorMetadataError",
        "event": "failed update user monitor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user monitor description error",
        "classDescription": "class contained all basic information/functinality of a failed update user monitor description error"
    }
