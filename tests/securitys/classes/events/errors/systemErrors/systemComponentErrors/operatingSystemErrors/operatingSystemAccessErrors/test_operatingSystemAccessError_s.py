"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.operatingSystemAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemAccessError
    target = OperatingSystemTarget()
