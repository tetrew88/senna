"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemReadOnlyError
    target = OperatingSystemTarget()
