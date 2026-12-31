"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStorageErrors.failedLoadElementManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadElementManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadElementManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadElementManager
    target = ElementManagerTarget()