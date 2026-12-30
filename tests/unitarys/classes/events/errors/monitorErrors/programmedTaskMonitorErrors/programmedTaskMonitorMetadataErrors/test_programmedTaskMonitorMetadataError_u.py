"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorMetadataErrors.programmedTaskMonitorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorMetadataError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorMetadataError, ProgrammedTaskMonitorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "programmedTaskMonitorMetadataError",
        "event": "programmed task monitor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task monitor metadata error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor metadata error"
    }
