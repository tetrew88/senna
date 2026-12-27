"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.failedInspectOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectOperatingSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectOperatingSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectOperatingSystem
    target = OperatingSystemTarget()
