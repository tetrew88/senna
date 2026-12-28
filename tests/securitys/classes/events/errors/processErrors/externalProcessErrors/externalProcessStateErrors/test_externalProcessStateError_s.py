"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessStateError
    target = ExternalProcessTarget()
