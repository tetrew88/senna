"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedCreateElementManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateElementManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateElementManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateElementManager
    target = ElementManagerTarget()