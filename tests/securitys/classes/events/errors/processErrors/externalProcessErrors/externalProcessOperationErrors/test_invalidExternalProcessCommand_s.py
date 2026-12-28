"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.invalidExternalProcessCommand import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidExternalProcessCommand_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidExternalProcessCommand

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidExternalProcessCommand
    target = ExternalProcessTarget()
