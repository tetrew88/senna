"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostMetadataErrors.failedUpdateHostExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHostExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHostExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHostExtraData
    target = HostTarget()
    mothers = (HostMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "hostMetadataError",
        "event": "failed update host extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update host extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update host extra data error"
    }
