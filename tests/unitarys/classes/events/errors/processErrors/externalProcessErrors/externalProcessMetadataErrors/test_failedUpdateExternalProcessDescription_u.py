"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessMetadataErrors.failedUpdateExternalProcessDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExternalProcessDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExternalProcessDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExternalProcessDescription
    target = ExternalProcessTarget()
    mothers = (FailedUpdateProcessDescription, ExternalProcessMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "externalProcessMetadataError",
        "event": "failed update external process description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update external process description error",
        "classDescription": "class contained all basic information/functinality of a failed update external process description error"
    }
