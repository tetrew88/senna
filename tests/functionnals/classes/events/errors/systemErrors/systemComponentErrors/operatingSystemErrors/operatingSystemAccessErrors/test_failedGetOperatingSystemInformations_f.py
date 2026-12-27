"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.failedGetOperatingSystemInformations import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetOperatingSystemInformations_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetOperatingSystemInformations

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedGetOperatingSystemInformations
    target = OperatingSystemTarget()
