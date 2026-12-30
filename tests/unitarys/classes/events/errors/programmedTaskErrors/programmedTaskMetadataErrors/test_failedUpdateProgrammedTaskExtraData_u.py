"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskMetadataErrors.failedUpdateProgrammedTaskExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskExtraData
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "programmedTaskMetadataError",
        "event": "failed update programmed task extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task extra data error"
    }
