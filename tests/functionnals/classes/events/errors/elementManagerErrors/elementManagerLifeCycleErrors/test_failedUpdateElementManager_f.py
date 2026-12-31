"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedUpdateElementManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateElementManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateElementManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateElementManager
    target = ElementManagerTarget()