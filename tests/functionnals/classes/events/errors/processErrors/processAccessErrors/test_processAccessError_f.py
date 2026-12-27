"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.processAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessAccessError
    target = ProcessTarget()
