"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessMetadataErrors.failedUpdateSennaProcessExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSennaProcessExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSennaProcessExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSennaProcessExtraData
    target = SennaProcessTarget()
    mothers = (FailedUpdateProcessExtraData, SennaProcessMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "sennaProcessMetadataError",
        "event": "failed update senna process extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update senna process extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update senna process extra data error"
    }
