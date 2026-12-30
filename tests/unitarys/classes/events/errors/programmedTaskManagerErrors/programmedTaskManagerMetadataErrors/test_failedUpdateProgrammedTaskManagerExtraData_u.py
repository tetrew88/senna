"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerMetadataErrors.failedUpdateProgrammedTaskManagerExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskManagerExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskManagerExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskManagerExtraData
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "programmedTaskManagerMetadataError",
        "event": "failed update programmed task manager extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task manager extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task manager extra data error"
    }
