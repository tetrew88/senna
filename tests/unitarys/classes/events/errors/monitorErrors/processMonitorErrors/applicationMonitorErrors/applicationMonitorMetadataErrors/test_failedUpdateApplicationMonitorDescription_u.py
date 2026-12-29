"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorMetadataErrors.failedUpdateApplicationMonitorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateApplicationMonitorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateApplicationMonitorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateApplicationMonitorDescription
    target = ApplicationMonitorTarget()
    mothers = (FailedUpdateProcessMonitorDescription, ApplicationMonitorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "applicationMonitorMetadataError",
        "event": "failed update application monitor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update application monitor description error",
        "classDescription": "class contained all basic information/functinality of a failed update application monitor description error"
    }
