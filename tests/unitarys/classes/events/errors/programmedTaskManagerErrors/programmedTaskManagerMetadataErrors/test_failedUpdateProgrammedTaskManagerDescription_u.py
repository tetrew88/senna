"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerMetadataErrors.failedUpdateProgrammedTaskManagerDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskManagerDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskManagerDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskManagerDescription
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "programmedTaskManagerMetadataError",
        "event": "failed update programmed task manager description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task manager description error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task manager description error"
    }
