"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessUnlockedError
    target = ProcessTarget()
