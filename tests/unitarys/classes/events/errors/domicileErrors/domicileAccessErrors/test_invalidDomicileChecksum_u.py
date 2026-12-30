"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAccessErrors.invalidDomicileChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidDomicileChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidDomicileChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidDomicileChecksum
    target = DomicileTarget()
    mothers = (DomicileAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "domicileAccessError",
        "event": "invalid domicile checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid domicile checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid domicile checksum error"
    }