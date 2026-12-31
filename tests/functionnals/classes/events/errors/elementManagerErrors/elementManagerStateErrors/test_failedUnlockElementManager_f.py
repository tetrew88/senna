"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedUnlockElementManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockElementManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockElementManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockElementManager
    target = ElementManagerTarget()