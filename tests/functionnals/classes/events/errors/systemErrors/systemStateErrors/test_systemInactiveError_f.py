"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemInactiveError
    target = SystemTarget()
