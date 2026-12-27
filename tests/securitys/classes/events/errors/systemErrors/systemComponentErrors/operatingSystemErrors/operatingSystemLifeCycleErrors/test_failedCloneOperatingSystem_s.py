"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedCloneOperatingSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneOperatingSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneOperatingSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneOperatingSystem
    target = OperatingSystemTarget()
