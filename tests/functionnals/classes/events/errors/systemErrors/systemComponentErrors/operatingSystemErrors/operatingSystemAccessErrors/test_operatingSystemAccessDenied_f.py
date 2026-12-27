"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.operatingSystemAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemAccessDenied
    target = OperatingSystemTarget()
