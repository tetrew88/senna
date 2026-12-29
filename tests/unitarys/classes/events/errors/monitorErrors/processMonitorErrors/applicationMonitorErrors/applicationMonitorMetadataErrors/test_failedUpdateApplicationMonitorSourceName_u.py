"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorMetadataErrors.failedUpdateApplicationMonitorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateApplicationMonitorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateApplicationMonitorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateApplicationMonitorSourceName
    target = ApplicationMonitorTarget()
    mothers = (FailedUpdateProcessMonitorSourceName, ApplicationMonitorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "applicationMonitorMetadataError",
        "event": "failed update application monitor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update application monitor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update application monitor source name error"
    }
