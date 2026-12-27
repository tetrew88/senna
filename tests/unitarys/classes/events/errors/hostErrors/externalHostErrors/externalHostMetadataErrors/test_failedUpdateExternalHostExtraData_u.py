"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostMetadataErrors.failedUpdateExternalHostExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExternalHostExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExternalHostExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExternalHostExtraData
    target = ExternalHostTarget()
    mothers = (FailedUpdateHostExtraData, ExternalHostMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "externalHostMetadataError",
        "event": "failed update external host extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update external host extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update external host extra data error"
    }
