"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessMetadataErrors.failedUpdateExternalProcessExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExternalProcessExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExternalProcessExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExternalProcessExtraData
    target = ExternalProcessTarget()
    mothers = (FailedUpdateProcessExtraData, ExternalProcessMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "externalProcessMetadataError",
        "event": "failed update external process extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update external process extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update external process extra data error"
    }
