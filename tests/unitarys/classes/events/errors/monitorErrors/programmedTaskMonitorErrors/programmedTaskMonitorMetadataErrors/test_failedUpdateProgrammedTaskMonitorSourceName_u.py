"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorMetadataErrors.failedUpdateProgrammedTaskMonitorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskMonitorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskMonitorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskMonitorSourceName
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedUpdateMonitorSourceName, ProgrammedTaskMonitorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "programmedTaskMonitorMetadataError",
        "event": "failed update programmed task monitor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task monitor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task monitor source name error"
    }
