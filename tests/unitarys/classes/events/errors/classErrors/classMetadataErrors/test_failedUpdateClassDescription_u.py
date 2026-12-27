"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateClassDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateClassDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateClassDescription
    target = MainClassTarget()
    mothers = (ClassMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "classMetadataError",
        "event": "failed update class description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update class description error",
        "classDescription": "class contained all basic information/functinality of a failed update class description error"
    }
