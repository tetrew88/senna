"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.processProtected import *
from tests.commons.commonTargetEventTests_s import *

class Test_processProtected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessProtected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessProtected
    target = ProcessTarget()
