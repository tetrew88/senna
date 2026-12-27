"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessUnlockedError
    target = ProcessTarget()
