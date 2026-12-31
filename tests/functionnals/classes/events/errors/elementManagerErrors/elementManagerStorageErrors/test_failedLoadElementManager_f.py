"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStorageErrors.failedLoadElementManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadElementManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadElementManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadElementManager
    target = ElementManagerTarget()