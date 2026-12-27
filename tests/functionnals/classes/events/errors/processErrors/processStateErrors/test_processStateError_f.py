"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessStateError
    target = ProcessTarget()
