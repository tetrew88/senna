"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedCloneElementManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneElementManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneElementManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneElementManager
    target = ElementManagerTarget()