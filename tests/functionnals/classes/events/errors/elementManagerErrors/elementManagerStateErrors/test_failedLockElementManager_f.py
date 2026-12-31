"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedLockElementManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockElementManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockElementManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockElementManager
    target = ElementManagerTarget()