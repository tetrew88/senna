"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedUnlockElementManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockElementManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockElementManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockElementManager
    target = ElementManagerTarget()