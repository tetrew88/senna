"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessError
    target = ExternalProcessTarget()
