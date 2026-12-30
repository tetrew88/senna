"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskMetadataErrors.failedUpdateProgrammedTaskDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskDescription
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "programmedTaskMetadataError",
        "event": "failed update programmed task description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task description error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task description error"
    }
