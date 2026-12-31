"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerLockedError
    target = ElementManagerTarget()