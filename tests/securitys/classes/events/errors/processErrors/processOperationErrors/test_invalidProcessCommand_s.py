"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.invalidProcessCommand import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidProcessCommand_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidProcessCommand

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidProcessCommand
    target = ProcessTarget()
