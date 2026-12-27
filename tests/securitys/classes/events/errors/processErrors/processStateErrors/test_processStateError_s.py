"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessStateError
    target = ProcessTarget()
