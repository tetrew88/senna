"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentUnlockedError
    target = SystemComponentTarget()
