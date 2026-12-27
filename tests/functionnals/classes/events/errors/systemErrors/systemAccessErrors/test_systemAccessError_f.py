"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.systemAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemAccessError
    target = SystemTarget()
