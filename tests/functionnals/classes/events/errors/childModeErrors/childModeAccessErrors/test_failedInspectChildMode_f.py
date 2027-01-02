"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAccessErrors.failedInspectChildMode import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectChildMode_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectChildMode

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectChildMode
    target = ChildModeTarget()
