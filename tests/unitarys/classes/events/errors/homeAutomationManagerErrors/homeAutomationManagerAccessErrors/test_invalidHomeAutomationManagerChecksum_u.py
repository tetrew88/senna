"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAccessErrors.invalidHomeAutomationManagerChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidHomeAutomationManagerChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidHomeAutomationManagerChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidHomeAutomationManagerChecksum
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "homeAutomationManagerAccessError",
        "event": "invalid home automation manager checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid home automation manager checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid home automation manager checksum error"
    }