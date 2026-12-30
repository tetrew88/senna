"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAccessErrors.failedCheckProgrammedTaskMonitorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProgrammedTaskMonitorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProgrammedTaskMonitorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProgrammedTaskMonitorChecksum
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedCheckMonitorChecksum, ProgrammedTaskMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "programmedTaskMonitorAccessError",
        "event": "failed check programmed task monitor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check programmed task monitor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check programmed task monitor checksum error"
    }
