"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostMetadataErrors.failedUpdateHostIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHostIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHostIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHostIdentity
    target = HostTarget()
    mothers = (HostMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "hostMetadataError",
        "event": "failed update host identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update host identity error",
        "classDescription": "class contained all basic information/functinality of a failed update host identity error"
    }
