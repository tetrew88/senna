"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessMetadataErrors.failedUpdateExternalProcessSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExternalProcessSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExternalProcessSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExternalProcessSourceName
    target = ExternalProcessTarget()
    mothers = (FailedUpdateProcessSourceName, ExternalProcessMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "externalProcessMetadataError",
        "event": "failed update external process source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update external process source name error",
        "classDescription": "class contained all basic information/functinality of a failed update external process source name error"
    }
