"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessMetadataErrors.failedUpdateExternalProcessIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExternalProcessIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExternalProcessIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExternalProcessIdentity
    target = ExternalProcessTarget()
    mothers = (FailedUpdateProcessIdentity, ExternalProcessMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "externalProcessMetadataError",
        "event": "failed update external process identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update external process identity error",
        "classDescription": "class contained all basic information/functinality of a failed update external process identity error"
    }
