"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedDisableElementManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableElementManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableElementManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableElementManager
    target = ElementManagerTarget()