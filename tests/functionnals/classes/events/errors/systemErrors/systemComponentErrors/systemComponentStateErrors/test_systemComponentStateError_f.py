"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentStateError
    target = SystemComponentTarget()
