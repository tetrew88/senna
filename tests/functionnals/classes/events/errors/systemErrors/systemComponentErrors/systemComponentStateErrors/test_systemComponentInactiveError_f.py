"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentInactiveError
    target = SystemComponentTarget()
