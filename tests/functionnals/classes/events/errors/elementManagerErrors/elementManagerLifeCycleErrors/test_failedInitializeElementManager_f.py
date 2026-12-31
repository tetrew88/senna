"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedInitializeElementManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeElementManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeElementManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeElementManager
    target = ElementManagerTarget()