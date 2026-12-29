"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAccessErrors.invalidApplicationMonitorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidApplicationMonitorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidApplicationMonitorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidApplicationMonitorChecksum
    target = ApplicationMonitorTarget()
    mothers = (InvalidProcessMonitorChecksum, ApplicationMonitorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "applicationMonitorAccessError",
        "event": "invalid application monitor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid application monitor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid application monitor checksum error"
    }
