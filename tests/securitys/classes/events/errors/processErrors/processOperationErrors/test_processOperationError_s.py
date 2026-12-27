"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.processOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessOperationError
    target = ProcessTarget()
