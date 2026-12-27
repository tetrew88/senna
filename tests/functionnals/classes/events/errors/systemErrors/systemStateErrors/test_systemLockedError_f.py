"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemLockedError
    target = SystemTarget()
