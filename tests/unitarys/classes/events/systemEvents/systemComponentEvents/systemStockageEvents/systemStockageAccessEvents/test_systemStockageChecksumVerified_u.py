"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageAccessEvents.systemStockageChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_systemStockageChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = SystemStockageChecksumVerified
    target = SystemStockageTarget()
    mothers = (SystemComponentChecksumVerified, FolderChecksumVerified, SystemStockageAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "systemStockageAccessEvent",
        "event": "system stockage checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage checksum verified event",
        "classDescription": "class contained all basic information/functinality of a system stockage checksum verified event"
    }
