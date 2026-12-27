"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostMetadataErrors.failedUpdateSennaHostExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSennaHostExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSennaHostExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSennaHostExtraData
    target = SennaHostTarget()
    mothers = (FailedUpdateHostExtraData, SennaHostMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "sennaHostMetadataError",
        "event": "failed update senna host extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update senna host extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update senna host extra data error"
    }
