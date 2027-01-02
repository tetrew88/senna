"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAccessErrors.failedCheckPersonAccessChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckPersonAccessChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPersonAccessChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckPersonAccessChecksum
    target = PersonAccessTarget()
    mothers = (PersonAccessAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "personAccessAccessError",
        "event": "failed check person access checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check person access checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check person access checksum error"
    }
