"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.operatingSystemAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemAccessError
    target = OperatingSystemTarget()
