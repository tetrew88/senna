"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemExtraData
    target = SystemTarget()
    mothers = (SystemMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "systemMetadataError",
        "event": "failed update system extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update system extra data error"
    }
