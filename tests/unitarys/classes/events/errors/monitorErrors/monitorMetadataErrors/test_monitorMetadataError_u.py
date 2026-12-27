"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorMetadataErrors.monitorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorMetadataError
    target = MonitorTarget()
    mothers = (ClassMetadataError, MonitorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "monitorMetadataError",
        "event": "monitor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of monitor metadata error",
        "classDescription": "class contained all basic information/functinality of all monitor metadata error of the core"
    }
