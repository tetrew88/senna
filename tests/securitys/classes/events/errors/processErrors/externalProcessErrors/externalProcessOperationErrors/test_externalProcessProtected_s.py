"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessProtected import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessProtected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessProtected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessProtected
    target = ExternalProcessTarget()
