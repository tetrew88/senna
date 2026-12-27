"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processMetadataErrors.failedUpdateProcessDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessDescription
    target = ProcessTarget()
    mothers = (ProcessMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "processMetadataError",
        "event": "failed update process description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update process description error",
        "classDescription": "class contained all basic information/functinality of a failed update process description error"
    }
