"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.invalidSennaProcessCommand import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidSennaProcessCommand_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidSennaProcessCommand

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidSennaProcessCommand
    target = SennaProcessTarget()
