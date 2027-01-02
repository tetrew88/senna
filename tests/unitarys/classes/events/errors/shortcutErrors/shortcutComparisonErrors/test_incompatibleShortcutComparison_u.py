"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutComparisonErrors.incompatibleShortcutComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleShortcutComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleShortcutComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleShortcutComparison
    target = ShortcutTarget()
    mothers = (ShortcutComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "shortcutComparisonError",
        "event": "incompatible shortcut comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible shortcut comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible shortcut comparison error"
    }
