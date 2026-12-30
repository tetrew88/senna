"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerAccessErrors.failedCheckProgrammedTaskManagerChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProgrammedTaskManagerChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProgrammedTaskManagerChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProgrammedTaskManagerChecksum
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "programmedTaskManagerAccessError",
        "event": "failed check programmed task manager checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check programmed task manager checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check programmed task manager checksum error"
    }
