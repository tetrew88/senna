"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.failedInspectOperatingSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectOperatingSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectOperatingSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectOperatingSystem
    target = OperatingSystemTarget()
