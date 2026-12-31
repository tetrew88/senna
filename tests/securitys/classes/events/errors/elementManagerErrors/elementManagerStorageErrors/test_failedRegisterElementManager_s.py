"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStorageErrors.failedRegisterElementManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterElementManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterElementManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterElementManager
    target = ElementManagerTarget()