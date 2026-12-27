"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessInactiveError
    target = ProcessTarget()
