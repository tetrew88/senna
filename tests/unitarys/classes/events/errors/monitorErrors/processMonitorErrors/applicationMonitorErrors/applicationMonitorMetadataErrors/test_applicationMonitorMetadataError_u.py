"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorMetadataErrors.applicationMonitorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorMetadataError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorMetadataError, ApplicationMonitorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "applicationMonitorMetadataError",
        "event": "application monitor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of application monitor metadata error",
        "classDescription": "class contained all basic information/functinality of an application monitor metadata error"
    }
