"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processMetadataErrors.failedUpdateProcessExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessExtraData
    target = ProcessTarget()
    mothers = (ProcessMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "processMetadataError",
        "event": "failed update process extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update process extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update process extra data error"
    }
