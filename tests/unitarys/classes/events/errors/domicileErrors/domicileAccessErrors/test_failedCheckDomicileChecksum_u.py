"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAccessErrors.failedCheckDomicileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckDomicileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckDomicileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckDomicileChecksum
    target = DomicileTarget()
    mothers = (DomicileAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "domicileAccessError",
        "event": "failed check domicile checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check domicile checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check domicile checksum error"
    }