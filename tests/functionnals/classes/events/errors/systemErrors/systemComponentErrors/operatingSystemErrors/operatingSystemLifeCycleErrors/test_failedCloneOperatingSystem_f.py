"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedCloneOperatingSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneOperatingSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneOperatingSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneOperatingSystem
    target = OperatingSystemTarget()
