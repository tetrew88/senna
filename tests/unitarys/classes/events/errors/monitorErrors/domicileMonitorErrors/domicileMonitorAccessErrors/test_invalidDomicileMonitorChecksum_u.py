"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAccessErrors.invalidDomicileMonitorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidDomicileMonitorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidDomicileMonitorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidDomicileMonitorChecksum
    target = DomicileMonitorTarget()
    mothers = (InvalidMonitorChecksum, DomicileMonitorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "domicileMonitorAccessError",
        "event": "invalid domicile monitor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid domicile monitor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid domicile monitor checksum error"
    }