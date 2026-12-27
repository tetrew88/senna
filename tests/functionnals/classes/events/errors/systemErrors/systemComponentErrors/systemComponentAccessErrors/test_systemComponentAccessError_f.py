"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.systemComponentAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentAccessError
    target = SystemComponentTarget()
