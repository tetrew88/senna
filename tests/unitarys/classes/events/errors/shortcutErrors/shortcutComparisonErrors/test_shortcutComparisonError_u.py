"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutComparisonErrors.shortcutComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_shortcutComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ShortcutComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ShortcutComparisonError
    target = ShortcutTarget()
    mothers = (ClassComparisonError, ShortcutError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "shortcutComparisonError",
        "event": "shortcut comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of shortcut comparison error",
        "classDescription": "class contained all basic information/functinality of all shortcut comparison error of the core"
    }
