"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessPriorityError
    target = ProcessTarget()
