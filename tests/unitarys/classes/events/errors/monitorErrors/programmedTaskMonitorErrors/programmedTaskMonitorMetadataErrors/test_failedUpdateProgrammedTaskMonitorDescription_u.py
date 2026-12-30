"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorMetadataErrors.failedUpdateProgrammedTaskMonitorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskMonitorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskMonitorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskMonitorDescription
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedUpdateMonitorDescription, ProgrammedTaskMonitorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "programmedTaskMonitorMetadataError",
        "event": "failed update programmed task monitor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task monitor description error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task monitor description error"
    }
