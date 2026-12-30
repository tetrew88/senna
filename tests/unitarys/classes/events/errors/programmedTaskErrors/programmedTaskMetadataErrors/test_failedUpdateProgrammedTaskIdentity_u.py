"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskMetadataErrors.failedUpdateProgrammedTaskIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskIdentity
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "programmedTaskMetadataError",
        "event": "failed update programmed task identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task identity error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task identity error"
    }
