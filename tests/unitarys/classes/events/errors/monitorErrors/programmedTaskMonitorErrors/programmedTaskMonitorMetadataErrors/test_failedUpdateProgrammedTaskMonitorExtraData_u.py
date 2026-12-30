"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorMetadataErrors.failedUpdateProgrammedTaskMonitorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskMonitorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskMonitorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskMonitorExtraData
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedUpdateMonitorExtraData, ProgrammedTaskMonitorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "programmedTaskMonitorMetadataError",
        "event": "failed update programmed task monitor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task monitor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task monitor extra data error"
    }
