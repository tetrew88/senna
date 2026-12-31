"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStorageErrors.failedSaveElementManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveElementManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveElementManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveElementManager
    target = ElementManagerTarget()