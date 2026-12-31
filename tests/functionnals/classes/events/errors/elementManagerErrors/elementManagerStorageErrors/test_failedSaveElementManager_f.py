"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStorageErrors.failedSaveElementManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveElementManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveElementManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveElementManager
    target = ElementManagerTarget()