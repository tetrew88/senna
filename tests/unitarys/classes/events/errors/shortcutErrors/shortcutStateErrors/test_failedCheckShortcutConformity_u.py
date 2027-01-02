"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.shortcutErrors.shortcutStateErrors.failedCheckShortcutConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckShortcutConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckShortcutConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckShortcutConformity
    target = ShortcutTarget()
    mothers = (ShortcutStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "shortcutStateError",
        "event": "failed check shortcut conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check shortcut conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check shortcut conformity error"
    }
