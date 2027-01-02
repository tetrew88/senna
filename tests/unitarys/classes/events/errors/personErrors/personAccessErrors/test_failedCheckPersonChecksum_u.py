"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAccessErrors.failedCheckPersonChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckPersonChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPersonChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckPersonChecksum
    target = PersonTarget()
    mothers = (PersonAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "personAccessError",
        "event": "failed check person checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check person checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check person checksum error"
    }
