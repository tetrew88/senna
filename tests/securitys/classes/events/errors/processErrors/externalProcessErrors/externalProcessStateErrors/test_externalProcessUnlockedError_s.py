"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessUnlockedError
    target = ExternalProcessTarget()
