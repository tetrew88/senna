"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerMetadataErrors.failedUpdateProgrammedTaskManagerSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskManagerSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskManagerSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskManagerSourceName
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "programmedTaskManagerMetadataError",
        "event": "failed update programmed task manager source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task manager source name error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task manager source name error"
    }
