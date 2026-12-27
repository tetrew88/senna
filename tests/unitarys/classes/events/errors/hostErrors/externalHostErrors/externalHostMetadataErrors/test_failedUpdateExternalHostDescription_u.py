"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostMetadataErrors.failedUpdateExternalHostDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExternalHostDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExternalHostDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExternalHostDescription
    target = ExternalHostTarget()
    mothers = (FailedUpdateHostDescription, ExternalHostMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "externalHostMetadataError",
        "event": "failed update external host description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update external host description error",
        "classDescription": "class contained all basic information/functinality of a failed update external host description error"
    }
