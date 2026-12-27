"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.processActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessActiveError
    target = ProcessTarget()
