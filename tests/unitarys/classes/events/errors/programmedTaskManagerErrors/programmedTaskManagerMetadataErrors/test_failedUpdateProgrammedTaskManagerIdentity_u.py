"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerMetadataErrors.failedUpdateProgrammedTaskManagerIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskManagerIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskManagerIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskManagerIdentity
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "programmedTaskManagerMetadataError",
        "event": "failed update programmed task manager identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task manager identity error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task manager identity error"
    }
