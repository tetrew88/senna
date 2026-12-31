"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerLockedError
    target = ElementManagerTarget()