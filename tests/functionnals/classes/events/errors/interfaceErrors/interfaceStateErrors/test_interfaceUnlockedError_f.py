"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceUnlockedError
    target = InterfaceTarget()
