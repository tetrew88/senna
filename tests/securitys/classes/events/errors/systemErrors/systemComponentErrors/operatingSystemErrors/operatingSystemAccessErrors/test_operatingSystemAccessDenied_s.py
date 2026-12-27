"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.operatingSystemAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemAccessDenied
    target = OperatingSystemTarget()
