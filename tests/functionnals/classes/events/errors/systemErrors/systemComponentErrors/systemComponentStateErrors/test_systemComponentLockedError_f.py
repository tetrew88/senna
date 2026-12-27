"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentLockedError
    target = SystemComponentTarget()
