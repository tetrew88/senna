"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedActivateElementManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateElementManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateElementManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateElementManager
    target = ElementManagerTarget()