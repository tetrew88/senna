"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostUnlockedError
    target = ExternalHostTarget()
