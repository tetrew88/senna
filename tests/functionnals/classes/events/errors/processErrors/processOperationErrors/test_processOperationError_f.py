"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.processOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessOperationError
    target = ProcessTarget()
