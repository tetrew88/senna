"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationMetadataErrors.failedUpdateApplicationIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateApplicationIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateApplicationIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateApplicationIdentity
    target = ApplicationTarget()
    mothers = (ApplicationMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "applicationMetadataError",
        "event": "failed update application identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update application identity error",
        "classDescription": "class contained all basic information/functinality of a failed update application identity error"
    }
