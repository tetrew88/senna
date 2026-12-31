"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStorageErrors.failedUnregisterElementManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterElementManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterElementManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterElementManager
    target = ElementManagerTarget()