"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskAccessErrors.failedCheckProgrammedTaskChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProgrammedTaskChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProgrammedTaskChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProgrammedTaskChecksum
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "programmedTaskAccessError",
        "event": "failed check programmed task checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check programmed task checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check programmed task checksum error"
    }
