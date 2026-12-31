"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerOperationErrors.failedOpenElementManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedOpenElementManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedOpenElementManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedOpenElementManager
    target = ElementManagerTarget()