"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutAccessErrors.invalidShortcutChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidShortcutChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidShortcutChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidShortcutChecksum
    target = ShortcutTarget()
    mothers = (ShortcutAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "shortcutAccessError",
        "event": "invalid shortcut checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid shortcut checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid shortcut checksum error"
    }
