"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.processNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_processNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessNotFound
    target = ProcessTarget()
