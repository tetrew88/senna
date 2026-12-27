"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemComponentExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemComponentExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemComponentExtraData
    target = SystemComponentTarget()
    mothers = (SystemComponentMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "systemComponentMetadataError",
        "event": "failed update system component extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system component extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update system component extra data error"
    }
