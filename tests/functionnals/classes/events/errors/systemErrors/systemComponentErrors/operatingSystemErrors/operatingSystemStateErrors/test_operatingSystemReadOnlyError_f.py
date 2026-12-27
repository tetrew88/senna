"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemReadOnlyError
    target = OperatingSystemTarget()
