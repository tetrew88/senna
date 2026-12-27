"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.processAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessAccessError
    target = ProcessTarget()
