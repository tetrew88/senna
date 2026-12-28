"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessOperationError
    target = ExternalProcessTarget()
