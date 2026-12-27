"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostMetadataErrors.failedUpdateExternalHostSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExternalHostSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExternalHostSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExternalHostSourceName
    target = ExternalHostTarget()
    mothers = (FailedUpdateHostSourceName, ExternalHostMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "externalHostMetadataError",
        "event": "failed update external host source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update external host source name error",
        "classDescription": "class contained all basic information/functinality of a failed update external host source name error"
    }
