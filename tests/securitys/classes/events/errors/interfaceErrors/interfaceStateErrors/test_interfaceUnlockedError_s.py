"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.interfaceUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceUnlockedError
    target = InterfaceTarget()
