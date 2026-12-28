"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAccessErrors.failedInspectApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectApplication
    target = ApplicationTarget()
