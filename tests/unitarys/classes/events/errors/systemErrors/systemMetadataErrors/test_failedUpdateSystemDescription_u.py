"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemDescription
    target = SystemTarget()
    mothers = (SystemMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "systemMetadataError",
        "event": "failed update system description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system description error",
        "classDescription": "class contained all basic information/functinality of a failed update system description error"
    }
