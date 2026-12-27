"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateClassExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateClassExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateClassExtraData
    target = MainClassTarget()
    mothers = (ClassMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "classMetadataError",
        "event": "failed update class extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update class extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update class extra data error"
    }
