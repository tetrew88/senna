"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAccessErrors.failedInspectChildMode import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectChildMode_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectChildMode

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectChildMode
    target = ChildModeTarget()
