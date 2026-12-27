"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessActiveError
    target = ProcessTarget()
