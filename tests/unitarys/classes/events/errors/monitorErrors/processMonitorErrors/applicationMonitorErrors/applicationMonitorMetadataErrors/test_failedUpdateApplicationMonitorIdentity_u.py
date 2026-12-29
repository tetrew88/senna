"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorMetadataErrors.failedUpdateApplicationMonitorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateApplicationMonitorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateApplicationMonitorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateApplicationMonitorIdentity
    target = ApplicationMonitorTarget()
    mothers = (FailedUpdateProcessMonitorIdentity, ApplicationMonitorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "applicationMonitorMetadataError",
        "event": "failed update application monitor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update application monitor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update application monitor identity error"
    }
