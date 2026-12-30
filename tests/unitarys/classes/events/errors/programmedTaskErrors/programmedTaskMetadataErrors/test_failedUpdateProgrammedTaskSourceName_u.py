"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskMetadataErrors.failedUpdateProgrammedTaskSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskSourceName
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "programmedTaskMetadataError",
        "event": "failed update programmed task source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task source name error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task source name error"
    }
