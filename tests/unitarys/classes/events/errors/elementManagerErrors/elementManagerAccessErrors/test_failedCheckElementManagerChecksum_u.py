"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAccessErrors.failedCheckElementManagerChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckElementManagerChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckElementManagerChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckElementManagerChecksum
    target = ElementManagerTarget()
    mothers = (ElementManagerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "elementManagerAccessError",
        "event": "failed check element manager checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check element manager checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check element manager checksum error"
    }