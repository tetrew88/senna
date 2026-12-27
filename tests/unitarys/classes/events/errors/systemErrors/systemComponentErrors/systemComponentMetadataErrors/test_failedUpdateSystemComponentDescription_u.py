"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemComponentDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemComponentDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemComponentDescription
    target = SystemComponentTarget()
    mothers = (SystemComponentMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "systemComponentMetadataError",
        "event": "failed update system component description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system component description error",
        "classDescription": "class contained all basic information/functinality of a failed update system component description error"
    }
