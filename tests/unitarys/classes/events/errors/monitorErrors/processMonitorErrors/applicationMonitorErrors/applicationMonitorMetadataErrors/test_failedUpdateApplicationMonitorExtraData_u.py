"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorMetadataErrors.failedUpdateApplicationMonitorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateApplicationMonitorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateApplicationMonitorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateApplicationMonitorExtraData
    target = ApplicationMonitorTarget()
    mothers = (FailedUpdateProcessMonitorExtraData, ApplicationMonitorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "applicationMonitorMetadataError",
        "event": "failed update application monitor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update application monitor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update application monitor extra data error"
    }
