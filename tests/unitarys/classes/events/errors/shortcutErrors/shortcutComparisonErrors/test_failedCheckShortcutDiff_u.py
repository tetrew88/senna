"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutComparisonErrors.failedCheckShortcutDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckShortcutDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckShortcutDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckShortcutDiff
    target = ShortcutTarget()
    mothers = (ShortcutComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "shortcutComparisonError",
        "event": "failed check shortcut diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check shortcut diff error",
        "classDescription": "class contained all basic information/functinality of a failed check shortcut diff error"
    }
