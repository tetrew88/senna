"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostMetadataErrors.failedUpdateExternalHostIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExternalHostIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExternalHostIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExternalHostIdentity
    target = ExternalHostTarget()
    mothers = (FailedUpdateHostIdentity, ExternalHostMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "externalHostMetadataError",
        "event": "failed update external host identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update external host identity error",
        "classDescription": "class contained all basic information/functinality of a failed update external host identity error"
    }
