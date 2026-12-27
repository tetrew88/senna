"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateClassIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateClassIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateClassIdentity
    target = MainClassTarget()
    mothers = (ClassMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "classMetadataError",
        "event": "failed update class identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update class identity error",
        "classDescription": "class contained all basic information/functinality of a failed update class identity error"
    }
