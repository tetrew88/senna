"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutComparisonErrors.failedCheckShortcutEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckShortcutEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckShortcutEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckShortcutEquality
    target = ShortcutTarget()
    mothers = (ShortcutComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "shortcutComparisonError",
        "event": "failed check shortcut equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check shortcut equality error",
        "classDescription": "class contained all basic information/functinality of a failed check shortcut equality error"
    }
