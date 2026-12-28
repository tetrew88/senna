"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessReadOnlyError
    target = ExternalProcessTarget()
