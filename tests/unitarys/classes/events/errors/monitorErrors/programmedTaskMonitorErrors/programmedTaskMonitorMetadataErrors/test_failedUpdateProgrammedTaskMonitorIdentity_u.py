"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorMetadataErrors.failedUpdateProgrammedTaskMonitorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskMonitorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskMonitorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskMonitorIdentity
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedUpdateMonitorIdentity, ProgrammedTaskMonitorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "programmedTaskMonitorMetadataError",
        "event": "failed update programmed task monitor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task monitor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task monitor identity error"
    }
