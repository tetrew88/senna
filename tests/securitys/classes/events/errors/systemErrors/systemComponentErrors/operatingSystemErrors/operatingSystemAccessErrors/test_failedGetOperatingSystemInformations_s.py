"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.failedGetOperatingSystemInformations import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetOperatingSystemInformations_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetOperatingSystemInformations

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetOperatingSystemInformations
    target = OperatingSystemTarget()
