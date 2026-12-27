"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentPriorityError
    target = SystemComponentTarget()
