"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAccessErrors.failedCheckPersonPreferenceChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckPersonPreferenceChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPersonPreferenceChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckPersonPreferenceChecksum
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "personPreferenceAccessError",
        "event": "failed check person preference checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check person preference checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check person preference checksum error"
    }
