"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAccessErrors.invalidProgrammedTaskMonitorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidProgrammedTaskMonitorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidProgrammedTaskMonitorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidProgrammedTaskMonitorChecksum
    target = ProgrammedTaskMonitorTarget()
    mothers = (InvalidMonitorChecksum, ProgrammedTaskMonitorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "programmedTaskMonitorAccessError",
        "event": "invalid programmed task monitor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid programmed task monitor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid programmed task monitor checksum error"
    }
