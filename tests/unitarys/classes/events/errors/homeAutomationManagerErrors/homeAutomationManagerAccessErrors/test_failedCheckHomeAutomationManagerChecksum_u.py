"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAccessErrors.failedCheckHomeAutomationManagerChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckHomeAutomationManagerChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckHomeAutomationManagerChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckHomeAutomationManagerChecksum
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "homeAutomationManagerAccessError",
        "event": "failed check home automation manager checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check home automation manager checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check home automation manager checksum error"
    }