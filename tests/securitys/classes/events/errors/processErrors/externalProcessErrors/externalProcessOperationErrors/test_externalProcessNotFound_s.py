"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessNotFound
    target = ExternalProcessTarget()
