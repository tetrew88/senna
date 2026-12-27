"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentActiveError
    target = SystemComponentTarget()
