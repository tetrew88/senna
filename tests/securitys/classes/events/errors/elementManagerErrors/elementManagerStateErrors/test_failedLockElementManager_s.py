"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedLockElementManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockElementManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockElementManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockElementManager
    target = ElementManagerTarget()