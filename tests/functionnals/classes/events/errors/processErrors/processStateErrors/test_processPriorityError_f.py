"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessPriorityError
    target = ProcessTarget()
