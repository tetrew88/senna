"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAccessErrors.failedCheckPersonAuthorizationChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckPersonAuthorizationChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPersonAuthorizationChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckPersonAuthorizationChecksum
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "personAuthorizationAccessError",
        "event": "failed check person authorization checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check person authorization checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check person authorization checksum error"
    }
