"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessInactiveError
    target = ProcessTarget()
