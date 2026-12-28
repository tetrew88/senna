"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessActiveError
    target = ExternalProcessTarget()
